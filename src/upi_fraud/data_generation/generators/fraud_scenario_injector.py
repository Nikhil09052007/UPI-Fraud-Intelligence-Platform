
import numpy as np
import pandas as pd


def inject_high_velocity_fraud(
    transactions: pd.DataFrame,
    config: dict,
    rng: np.random.Generator,
) -> tuple[pd.DataFrame, dict]:
    """
    Inject high-velocity fraud into synthetic transactions.

    A high-velocity pattern consists of multiple transactions
    from the same sender within a configured time window.

    Returns:
        Updated transaction DataFrame and injection metadata.
    """

    result = transactions.copy(deep=True)

    fraud_config = config["fraud"]
    scenario_config = fraud_config["scenarios"]["high_velocity"]

    if not scenario_config["enabled"]:
        return result, {
            "scenario": "high_velocity",
            "enabled": False,
            "injected_transactions": 0,
        }

    # 1. Read and validate scenario parameters.
    target_ratio = float(fraud_config["target_ratio"])
    scenario_weight = float(scenario_config["weight"])
    window_minutes = int(scenario_config["window_minutes"])
    burst_size = int(scenario_config["transactions_per_burst"])

    if not 0 < target_ratio <= 1:
        raise ValueError("Fraud target ratio must be between 0 and 1.")

    if not 0 < scenario_weight <= 1:
        raise ValueError("Scenario weight must be between 0 and 1.")

    if not 0 < window_minutes <= 1440:
        raise ValueError("Window must be between 1 and 1440 minutes.")

    if burst_size < 2:
        raise ValueError("Transactions per burst must be at least 2.")

    required_columns = {"sender_user_id", "timestamp"}

    missing_columns = required_columns - set(result.columns)

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {sorted(missing_columns)}"
        )

    if result["sender_user_id"].isna().any():
        raise ValueError("sender_user_id contains missing values.")

    result["timestamp"] = pd.to_datetime(
        result["timestamp"],
        errors="raise",
    )

    if result["timestamp"].isna().any():
        raise ValueError("timestamp contains missing values.")

    # 2. Initialize ground-truth labels.
    if "is_fraud" not in result.columns:
        result["is_fraud"] = 0
    else:
        result["is_fraud"] = (
            result["is_fraud"].fillna(0).astype("int8")
        )

    if "fraud_scenario" not in result.columns:
        result["fraud_scenario"] = pd.NA

    if "fraud_reason" not in result.columns:
        result["fraud_reason"] = pd.NA

    # 3. Calculate scenario allocation.
    target_count = round(
        len(result) * target_ratio * scenario_weight
    )

    if target_count == 0:
        raise ValueError("Calculated fraud target is zero.")

    if target_count % burst_size != 0:
        raise ValueError(
            f"Target count ({target_count}) must be divisible by "
            f"transactions_per_burst ({burst_size})."
        )

    required_users = target_count // burst_size

    # 4. Identify eligible users.
    normal_transactions = result.loc[
        result["is_fraud"] == 0
    ]

    user_transaction_counts = (
        normal_transactions.groupby("sender_user_id").size()
    )

    eligible_users = user_transaction_counts[
        user_transaction_counts >= burst_size
    ].index.to_numpy()

    if len(eligible_users) < required_users:
        raise ValueError(
            f"Insufficient eligible users. "
            f"Required: {required_users}; "
            f"Available: {len(eligible_users)}."
        )

    # 5. Select unique users.
    selected_users = rng.choice(
        eligible_users,
        size=required_users,
        replace=False,
    )

    window_seconds = window_minutes * 60
    injected_indices = []

    # 6. Construct high-velocity bursts.
    for user_id in selected_users:

        user_transactions = normal_transactions.loc[
            normal_transactions["sender_user_id"] == user_id
        ]

        selected_indices = rng.choice(
            user_transactions.index.to_numpy(),
            size=burst_size,
            replace=False,
        )

        # Select a date already represented in this user's
        # selected transactions.
        selected_dates = (
            result.loc[selected_indices, "timestamp"]
            .dt.normalize()
        )

        burst_date = selected_dates.iloc[
            int(rng.integers(0, len(selected_dates)))
        ]

        # Generate unique timestamps within the same day.
        start_second = int(
            rng.integers(
                0,
                86400 - window_seconds + 1,
            )
        )

        offsets = np.sort(
            rng.choice(
                np.arange(window_seconds + 1),
                size=burst_size,
                replace=False,
            )
        )

        new_timestamps = (
            burst_date
            + pd.to_timedelta(
                start_second + offsets,
                unit="s",
            )
        )

        # Assign timestamps in chronological order.
        selected_indices = (
            result.loc[selected_indices, "timestamp"]
            .sort_values()
            .index.to_numpy()
        )

        result.loc[
            selected_indices, "timestamp"
        ] = new_timestamps.to_numpy()

        # Apply ground-truth labels.
        result.loc[selected_indices, "is_fraud"] = 1

        result.loc[
            selected_indices, "fraud_scenario"
        ] = "high_velocity"

        result.loc[
            selected_indices, "fraud_reason"
        ] = (
            f"{burst_size} transactions from the same sender "
            f"within {window_minutes} minutes"
        )

        injected_indices.extend(selected_indices.tolist())

    result["is_fraud"] = result["is_fraud"].astype("int8")

    # 7. Generate injection metadata.
    metadata = {
        "scenario": "high_velocity",
        "enabled": True,
        "target_transactions": target_count,
        "injected_transactions": len(injected_indices),
        "selected_users": len(selected_users),
        "transactions_per_burst": burst_size,
        "window_minutes": window_minutes,
        "fraud_ratio": len(injected_indices) / len(result),
    }

    return result, metadata



# Type 2 function for unsual transaction fraud

def inject_unusual_amount_fraud(
    transactions: pd.DataFrame,
    config: dict,
    rng: np.random.Generator,
) -> tuple[pd.DataFrame, dict]:
    """
    Inject unusual-amount fraud using sender-specific
    historical transaction behaviour.

    Each selected sender receives one unusually large
    transaction based on their personal spending baseline.
    """

    result = transactions.copy(deep=True)

    fraud_config = config["fraud"]
    scenario_config = fraud_config["scenarios"]["unusual_amount"]

    if not scenario_config["enabled"]:
        return result, {
            "scenario": "unusual_amount",
            "enabled": False,
            "injected_transactions": 0,
        }

    # 1. Read configuration.
    target_ratio = float(fraud_config["target_ratio"])
    scenario_weight = float(scenario_config["weight"])

    minimum_history = int(
        scenario_config["minimum_history_transactions"]
    )
    amount_multiplier = float(
        scenario_config["amount_multiplier"]
    )
    mad_multiplier = float(
        scenario_config["mad_multiplier"]
    )

    maximum_amount = float(
        config["transactions"]["amount"]["max"]
    )

    if not 0 < target_ratio <= 1:
        raise ValueError("Invalid fraud target ratio.")

    if not 0 < scenario_weight <= 1:
        raise ValueError("Invalid scenario weight.")

    if minimum_history < 2:
        raise ValueError("Minimum history must be at least 2.")

    if amount_multiplier <= 1 or mad_multiplier <= 0:
        raise ValueError("Invalid anomaly threshold parameters.")

    required_columns = {
        "sender_user_id",
        "amount",
        "is_fraud",
    }

    missing_columns = required_columns - set(result.columns)

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {sorted(missing_columns)}"
        )

    # 2. Calculate the scenario target.
    target_count = round(
        len(result) * target_ratio * scenario_weight
    )

    if target_count <= 0:
        raise ValueError("Unusual-amount target is zero.")

    # 3. Identify normal transactions.
    normal_transactions = result.loc[
        result["is_fraud"] == 0
    ]

    user_groups = {
        user_id: group
        for user_id, group in normal_transactions.groupby(
            "sender_user_id"
        )
        if len(group) >= minimum_history + 1
    }

    if len(user_groups) < target_count:
        raise ValueError(
            f"Insufficient eligible users. "
            f"Required: {target_count}; "
            f"Available: {len(user_groups)}."
        )

    # 4. Select distinct users and construct anomalies.
    selected_users = rng.permutation(
        np.array(list(user_groups.keys()), dtype=object)
    )

    injected_indices = []
    baseline_details = []

    for user_id in selected_users:

        if len(injected_indices) >= target_count:
            break

        user_transactions = user_groups[user_id]

        # Select one transaction to modify.
        target_index = int(
            rng.choice(user_transactions.index.to_numpy())
        )

        # Use the remaining transactions as historical behaviour.
        history = user_transactions.drop(index=target_index)

        historical_amounts = history["amount"].astype(float)

        baseline_median = float(
            historical_amounts.median()
        )

        # Median Absolute Deviation (MAD).
        mad = float(
            (historical_amounts - baseline_median)
            .abs()
            .median()
        )

        # Avoid zero or unrealistically small deviation estimates.
        robust_deviation = max(
            mad,
            baseline_median * 0.25,
        )

        # Calculate the user's unusual-amount threshold.
        anomaly_threshold = max(
            baseline_median * amount_multiplier,
            baseline_median + mad_multiplier * robust_deviation,
        )

        # Skip users whose anomaly cannot fit within the
        # configured maximum transaction amount.
        if anomaly_threshold > maximum_amount:
            continue

        fraud_amount = round(anomaly_threshold, 2)

        if fraud_amount <= baseline_median:
            continue

        # 5. Modify only the transaction amount.
        result.at[target_index, "amount"] = fraud_amount

        # 6. Assign ground-truth labels.
        result.at[target_index, "is_fraud"] = 1

        result.at[target_index, "fraud_scenario"] = (
            "unusual_amount"
        )

        result.at[target_index, "fraud_reason"] = (
            f"Transaction amount {fraud_amount:.2f} is unusually "
            f"high compared with sender median "
            f"{baseline_median:.2f}"
        )

        injected_indices.append(target_index)

        baseline_details.append({
            "sender_user_id": str(user_id),
            "baseline_median": round(baseline_median, 2),
            "baseline_mad": round(mad, 2),
            "injected_amount": fraud_amount,
        })

    # 7. Ensure the requested allocation was achieved.
    if len(injected_indices) != target_count:
        raise ValueError(
            f"Could inject only {len(injected_indices)} "
            f"of {target_count} unusual-amount transactions. "
            "Review the amount limit or scenario parameters."
        )

    result["is_fraud"] = result["is_fraud"].astype("int8")

    # 8. Return metadata.
    metadata = {
        "scenario": "unusual_amount",
        "enabled": True,
        "target_transactions": target_count,
        "injected_transactions": len(injected_indices),
        "selected_users": len(baseline_details),
        "minimum_history_transactions": minimum_history,
        "amount_multiplier": amount_multiplier,
        "mad_multiplier": mad_multiplier,
        "maximum_amount": maximum_amount,
        "fraud_ratio": len(injected_indices) / len(result),
        "baseline_details": baseline_details,
    }

    return result, metadata

def inject_unusual_device_fraud(
    transactions: pd.DataFrame,
    devices: pd.DataFrame,
    config: dict,
    rng: np.random.Generator,
) -> tuple[pd.DataFrame, dict]:
    """
    Inject unusual-device fraud using sender-specific device history.

    A selected sender performs a transaction using a device that:
    1. Belongs to that sender.
    2. Was registered by the transaction date.
    3. Was not used by that sender in any earlier transaction.
    4. Is different from the transaction's original device.

    Returns:
        Updated transaction DataFrame and injection metadata.
    """

    result = transactions.copy(deep=True)

    fraud_config = config["fraud"]
    scenario_config = fraud_config["scenarios"]["unusual_device"]

    if not scenario_config["enabled"]:
        return result, {
            "scenario": "unusual_device",
            "enabled": False,
            "injected_transactions": 0,
        }

    # 1. Read configuration.
    target_ratio = float(fraud_config["target_ratio"])
    scenario_weight = float(scenario_config["weight"])

    if not 0 < target_ratio <= 1:
        raise ValueError("Invalid fraud target ratio.")

    if not 0 < scenario_weight <= 1:
        raise ValueError("Invalid scenario weight.")

    # 2. Validate required columns.
    transaction_columns = {
        "transaction_id",
        "sender_user_id",
        "device_id",
        "timestamp",
        "is_fraud",
    }

    device_columns = {
        "device_id",
        "user_id",
        "registration_date",
    }

    missing_transaction_columns = (
        transaction_columns - set(result.columns)
    )

    missing_device_columns = (
        device_columns - set(devices.columns)
    )

    if missing_transaction_columns:
        raise ValueError(
            "Missing transaction columns: "
            f"{sorted(missing_transaction_columns)}"
        )

    if missing_device_columns:
        raise ValueError(
            "Missing device columns: "
            f"{sorted(missing_device_columns)}"
        )

    if devices["device_id"].duplicated().any():
        raise ValueError("Device IDs must be unique.")

    if devices[["device_id", "user_id"]].isna().any().any():
        raise ValueError("Device ownership information contains missing values.")

    if result["sender_user_id"].isna().any():
        raise ValueError("sender_user_id contains missing values.")

    if result["timestamp"].isna().any():
        raise ValueError("Transaction timestamps contain missing values.")

    if result["is_fraud"].isna().any():
        raise ValueError("is_fraud contains missing values.")

    # 3. Normalize date columns.
    result["timestamp"] = pd.to_datetime(
        result["timestamp"],
        errors="raise",
    )

    device_data = devices.copy()

    device_data["registration_date"] = pd.to_datetime(
        device_data["registration_date"],
        errors="raise",
    )

    if device_data["registration_date"].isna().any():
        raise ValueError("Device registration dates contain missing values.")

    # 4. Calculate target allocation.
    target_count = round(
        len(result) * target_ratio * scenario_weight
    )

    if target_count <= 0:
        raise ValueError("Unusual-device target is zero.")

    # 5. Identify normal transactions.
    normal_transactions = result.loc[
        result["is_fraud"] == 0
    ]

    # Build a mapping of registered devices to their owners.
    user_devices = {
        user_id: group
        for user_id, group in device_data.groupby("user_id")
    }

    # 6. Find eligible transaction-device combinations.
    eligible_users = {}

    for user_id, user_transactions in normal_transactions.groupby(
        "sender_user_id"
    ):

        owned_devices = user_devices.get(user_id)

        if owned_devices is None or len(owned_devices) < 2:
            continue

        user_history = result.loc[
            result["sender_user_id"] == user_id
        ].sort_values("timestamp")

        eligible_options = []

        for transaction_index, transaction in (
            user_transactions.sort_values("timestamp").iterrows()
        ):

            transaction_time = transaction["timestamp"]
            original_device = transaction["device_id"]

            # All devices used before this transaction.
            previous_transactions = user_history.loc[
                user_history["timestamp"] < transaction_time
            ]

            previously_used_devices = set(
                previous_transactions["device_id"].dropna()
            )

            # Candidate devices must belong to this sender,
            # be registered by transaction time, and be
            # absent from their previous transaction history.
            candidates = owned_devices.loc[
                owned_devices["registration_date"] <= transaction_time
            ]

            candidates = candidates.loc[
                ~candidates["device_id"].isin(
                    previously_used_devices
                )
            ]

            # Do not select the transaction's existing device.
            candidates = candidates.loc[
                candidates["device_id"] != original_device
            ]

            if candidates.empty:
                continue

            candidate_device_ids = candidates[
                "device_id"
            ].to_numpy()

            eligible_options.append(
                (transaction_index, candidate_device_ids)
            )

        if eligible_options:
            eligible_users[user_id] = eligible_options

    # 7. Check whether the target can be achieved.
    if len(eligible_users) < target_count:
        raise ValueError(
            f"Insufficient eligible users for unusual-device fraud. "
            f"Required: {target_count}; "
            f"Available: {len(eligible_users)}."
        )

    # 8. Select distinct users and inject anomalies.
    selected_users = rng.permutation(
        np.array(list(eligible_users.keys()), dtype=object)
    )[:target_count]

    injected_indices = []
    injection_details = []

    for user_id in selected_users:

        eligible_options = eligible_users[user_id]

        # Select one eligible transaction for this sender.
        option_index = int(
            rng.integers(0, len(eligible_options))
        )

        transaction_index, candidate_device_ids = (
            eligible_options[option_index]
        )

        # Select a previously unseen device belonging to the sender.
        unusual_device_id = rng.choice(candidate_device_ids)

        original_device_id = result.at[
            transaction_index, "device_id"
        ]

        # Modify only the device and ground-truth metadata.
        result.at[
            transaction_index, "device_id"
        ] = unusual_device_id

        result.at[
            transaction_index, "is_fraud"
        ] = 1

        result.at[
            transaction_index, "fraud_scenario"
        ] = "unusual_device"

        result.at[
            transaction_index, "fraud_reason"
        ] = (
            f"Transaction performed using previously unseen "
            f"device {unusual_device_id} belonging to sender "
            f"{user_id}"
        )

        injected_indices.append(transaction_index)

        injection_details.append({
            "sender_user_id": str(user_id),
            "transaction_id": str(
                result.at[transaction_index, "transaction_id"]
            ),
            "original_device_id": str(original_device_id),
            "injected_device_id": str(unusual_device_id),
        })

    # 9. Verify device ownership after injection.
    ownership_check = result.loc[
        result.index.isin(injected_indices),
        ["sender_user_id", "device_id"],
    ].merge(
        device_data[["device_id", "user_id"]],
        on="device_id",
        how="left",
        validate="many_to_one",
    )

    if not (
        ownership_check["sender_user_id"]
        == ownership_check["user_id"]
    ).all():
        raise AssertionError(
            "Device ownership violation detected after injection."
        )

    if len(injected_indices) != target_count:
        raise AssertionError(
            "Unusual-device injection count does not match target."
        )

    result["is_fraud"] = result["is_fraud"].astype("int8")

    # 10. Return metadata.
    metadata = {
        "scenario": "unusual_device",
        "enabled": True,
        "target_transactions": target_count,
        "injected_transactions": len(injected_indices),
        "selected_users": len(selected_users),
        "device_ownership_validated": True,
        "fraud_ratio": len(injected_indices) / len(result),
        "injection_details": injection_details,
    }

    return result, metadata

def inject_unusual_timing_fraud(
    transactions: pd.DataFrame,
    config: dict,
    rng: np.random.Generator,
) -> tuple[pd.DataFrame, dict]:
    """
    Inject unusual-timing fraud using sender-specific
    historical transaction behaviour.

    A selected sender receives one transaction during
    off-hours despite having a normal historical pattern.

    Returns:
        Updated transaction DataFrame and injection metadata.
    """

    result = transactions.copy(deep=True)

    fraud_config = config["fraud"]
    scenario_config = fraud_config["scenarios"]["unusual_timing"]

    if not scenario_config["enabled"]:
        return result, {
            "scenario": "unusual_timing",
            "enabled": False,
            "injected_transactions": 0,
        }

    # 1. Read configuration.
    target_ratio = float(fraud_config["target_ratio"])
    scenario_weight = float(scenario_config["weight"])

    preferred_hours = config["behaviour"][
        "preferred_transaction_hours"
    ]

    preferred_start = int(preferred_hours["start"])
    preferred_end = int(preferred_hours["end"])

    # Off-hours are deliberately defined as 00:00–05:59.
    unusual_start_hour = 0
    unusual_end_hour = 6

    # 2. Validate configuration.
    if not 0 < target_ratio <= 1:
        raise ValueError("Invalid fraud target ratio.")

    if not 0 < scenario_weight <= 1:
        raise ValueError("Invalid scenario weight.")

    if not (
        0 <= preferred_start < preferred_end <= 24
    ):
        raise ValueError("Invalid preferred transaction hours.")

    required_columns = {
        "transaction_id",
        "sender_user_id",
        "timestamp",
        "is_fraud",
    }

    missing_columns = required_columns - set(result.columns)

    if missing_columns:
        raise ValueError(
            f"Missing transaction columns: {sorted(missing_columns)}"
        )

    if result["sender_user_id"].isna().any():
        raise ValueError("sender_user_id contains missing values.")

    if result["is_fraud"].isna().any():
        raise ValueError("is_fraud contains missing values.")

    result["timestamp"] = pd.to_datetime(
        result["timestamp"],
        errors="raise",
    )

    if result["timestamp"].isna().any():
        raise ValueError("Transaction timestamps contain missing values.")

    # 3. Calculate target allocation.
    target_count = round(
        len(result) * target_ratio * scenario_weight
    )

    if target_count <= 0:
        raise ValueError("Unusual-timing target is zero.")

    # 4. Identify normal transactions only.
    # Previously injected fraud must not contaminate historical behaviour.
    normal_transactions = result.loc[
        result["is_fraud"] == 0
    ].copy()

    normal_transactions["transaction_hour"] = (
        normal_transactions["timestamp"].dt.hour
    )

    # 5. Identify eligible senders.
    eligible_users = {}

    minimum_history = 2

    for user_id, user_transactions in normal_transactions.groupby(
        "sender_user_id"
    ):

        # Require at least two historical transactions
        # and one transaction to modify.
        if len(user_transactions) < minimum_history + 1:
            continue

        user_transactions = user_transactions.sort_values(
            "timestamp"
        )

        eligible_options = []

        for target_index, target_transaction in (
            user_transactions.iterrows()
        ):

            # Historical transactions exclude the selected target.
            history = user_transactions.drop(
                index=target_index
            )

            historical_hours = (
                history["timestamp"].dt.hour
            )

            # The sender's previous transactions must fall
            # inside the configured preferred activity window.
            historical_pattern_is_normal = (
                (historical_hours >= preferred_start)
                & (historical_hours < preferred_end)
            ).all()

            if not historical_pattern_is_normal:
                continue

            eligible_options.append(target_index)

        if eligible_options:
            eligible_users[user_id] = eligible_options

    # 6. Check whether the requested allocation is achievable.
    if len(eligible_users) < target_count:
        raise ValueError(
            f"Insufficient eligible users for unusual-timing fraud. "
            f"Required: {target_count}; "
            f"Available: {len(eligible_users)}."
        )

    # 7. Select distinct senders.
    selected_users = rng.choice(
        np.array(list(eligible_users.keys()), dtype=object),
        size=target_count,
        replace=False,
    )

    injected_indices = []
    injection_details = []

    # 8. Inject unusual transaction timestamps.
    for user_id in selected_users:

        eligible_indices = eligible_users[user_id]

        target_index = int(
            rng.choice(
                np.asarray(eligible_indices)
            )
        )

        original_timestamp = result.at[
            target_index, "timestamp"
        ]

        # Preserve the original transaction date.
        transaction_date = original_timestamp.normalize()

        # Generate a random time between 00:00 and 05:59:59.
        unusual_hour = int(
            rng.integers(
                unusual_start_hour,
                unusual_end_hour,
            )
        )

        unusual_minute = int(
            rng.integers(0, 60)
        )

        unusual_second = int(
            rng.integers(0, 60)
        )

        unusual_timestamp = (
            transaction_date
            + pd.Timedelta(hours=unusual_hour)
            + pd.Timedelta(minutes=unusual_minute)
            + pd.Timedelta(seconds=unusual_second)
        )

        # Modify the timestamp.
        result.at[
            target_index, "timestamp"
        ] = unusual_timestamp

        # Apply ground-truth labels.
        result.at[
            target_index, "is_fraud"
        ] = 1

        result.at[
            target_index, "fraud_scenario"
        ] = "unusual_timing"

        result.at[
            target_index, "fraud_reason"
        ] = (
            f"Transaction occurred at "
            f"{unusual_timestamp.strftime('%H:%M:%S')} "
            f"outside sender's preferred transaction hours"
        )

        injected_indices.append(target_index)

        injection_details.append({
            "sender_user_id": str(user_id),
            "transaction_id": str(
                result.at[target_index, "transaction_id"]
            ),
            "original_timestamp": str(original_timestamp),
            "injected_timestamp": str(unusual_timestamp),
        })

    # 9. Verify injection count and off-hours timestamps.
    injected_transactions = result.loc[injected_indices]

    injected_hours = injected_transactions[
        "timestamp"
    ].dt.hour

    if not (
        (injected_hours >= unusual_start_hour)
        & (injected_hours < unusual_end_hour)
    ).all():
        raise AssertionError(
            "Unusual-timing injection contains invalid hours."
        )

    # Verify that original dates were preserved.
    original_dates = pd.to_datetime(
        [
            detail["original_timestamp"]
            for detail in injection_details
        ]
    ).normalize()

    injected_dates = injected_transactions[
        "timestamp"
    ].dt.normalize().to_numpy()

    if not np.array_equal(
        original_dates.to_numpy(),
        injected_dates,
    ):
        raise AssertionError(
            "Original transaction dates were not preserved."
        )

    result["is_fraud"] = result["is_fraud"].astype("int8")

    # 10. Generate metadata.
    metadata = {
        "scenario": "unusual_timing",
        "enabled": True,
        "target_transactions": target_count,
        "injected_transactions": len(injected_indices),
        "selected_users": len(selected_users),
        "preferred_hours": {
            "start": preferred_start,
            "end": preferred_end,
        },
        "unusual_hours": {
            "start": unusual_start_hour,
            "end": unusual_end_hour - 1,
        },
        "minimum_history_transactions": minimum_history,
        "transaction_dates_preserved": True,
        "fraud_ratio": len(injected_indices) / len(result),
        "injection_details": injection_details,
    }

    return result, metadata

def inject_suspicious_beneficiary_fraud(
    transactions: pd.DataFrame,
    beneficiaries: pd.DataFrame,
    config: dict,
    rng: np.random.Generator,
) -> tuple[pd.DataFrame, dict]:
    """
    Inject suspicious-beneficiary fraud into synthetic transactions.

    A selected sender performs a P2P transaction using a beneficiary
    belonging to that sender whose status is not ACTIVE.

    The beneficiary and receiver account relationship remains valid.

    Returns:
        Updated transaction DataFrame and injection metadata.
    """

    result = transactions.copy(deep=True)

    fraud_config = config["fraud"]
    scenario_config = fraud_config["scenarios"]["suspicious_beneficiary"]

    if not scenario_config["enabled"]:
        return result, {
            "scenario": "suspicious_beneficiary",
            "enabled": False,
            "injected_transactions": 0,
        }

    # 1. Read and validate configuration.
    target_ratio = float(fraud_config["target_ratio"])
    scenario_weight = float(scenario_config["weight"])

    if not 0 < target_ratio <= 1:
        raise ValueError("Invalid fraud target ratio.")

    if not 0 < scenario_weight <= 1:
        raise ValueError("Invalid scenario weight.")

    transaction_columns = {
        "transaction_id",
        "sender_user_id",
        "transaction_type",
        "receiver_account_id",
        "beneficiary_id",
        "is_fraud",
    }

    beneficiary_columns = {
        "beneficiary_id",
        "sender_user_id",
        "receiver_account_id",
        "beneficiary_status",
    }

    missing_transaction_columns = (
        transaction_columns - set(result.columns)
    )

    missing_beneficiary_columns = (
        beneficiary_columns - set(beneficiaries.columns)
    )

    if missing_transaction_columns:
        raise ValueError(
            "Missing transaction columns: "
            f"{sorted(missing_transaction_columns)}"
        )

    if missing_beneficiary_columns:
        raise ValueError(
            "Missing beneficiary columns: "
            f"{sorted(missing_beneficiary_columns)}"
        )

    if beneficiaries["beneficiary_id"].duplicated().any():
        raise ValueError("Beneficiary IDs must be unique.")

    if beneficiaries[
        ["beneficiary_id", "sender_user_id",
         "receiver_account_id", "beneficiary_status"]
    ].isna().any().any():
        raise ValueError(
            "Beneficiary records contain missing required values."
        )

    if result["sender_user_id"].isna().any():
        raise ValueError("Transaction sender IDs contain missing values.")

    if result["is_fraud"].isna().any():
        raise ValueError("Transaction fraud labels contain missing values.")

    # 2. Calculate target allocation.
    target_count = round(
        len(result) * target_ratio * scenario_weight
    )

    if target_count <= 0:
        raise ValueError("Suspicious-beneficiary target is zero.")

    # 3. Identify non-active beneficiaries.
    # Any status other than ACTIVE is treated as suspicious.
    beneficiary_data = beneficiaries.copy()

    beneficiary_data["_normalized_status"] = (
        beneficiary_data["beneficiary_status"]
        .astype(str)
        .str.strip()
        .str.upper()
    )

    suspicious_beneficiaries = beneficiary_data.loc[
        beneficiary_data["_normalized_status"] != "ACTIVE"
    ].copy()

    if suspicious_beneficiaries.empty:
        raise ValueError(
            "No non-active beneficiaries are available."
        )

    # 4. Identify normal P2P transactions.
    normal_p2p = result.loc[
        (result["is_fraud"] == 0)
        & (
            result["transaction_type"]
            .astype(str)
            .str.strip()
            .str.upper() == "P2P"
        )
    ]

    # 5. Build a sender-specific beneficiary mapping.
    suspicious_by_sender = {
        sender_id: group
        for sender_id, group in suspicious_beneficiaries.groupby(
            "sender_user_id"
        )
    }

    # 6. Find eligible transactions.
    # A sender must own at least one non-active beneficiary
    # different from the beneficiary already used.
    eligible_options = {}

    for transaction_index, transaction in normal_p2p.iterrows():

        sender_id = transaction["sender_user_id"]
        current_beneficiary = transaction["beneficiary_id"]
        current_receiver = transaction["receiver_account_id"]

        sender_beneficiaries = suspicious_by_sender.get(sender_id)

        if sender_beneficiaries is None:
            continue

        candidates = sender_beneficiaries.loc[
            (
                sender_beneficiaries["beneficiary_id"]
                != current_beneficiary
            )
            & (
                sender_beneficiaries["receiver_account_id"]
                != current_receiver
            )
        ]

        if candidates.empty:
            continue

        eligible_options.setdefault(sender_id, []).append(
            (transaction_index, candidates)
        )

    # 7. Require enough distinct eligible senders.
    eligible_users = list(eligible_options.keys())

    if len(eligible_users) < target_count:
        raise ValueError(
            "Insufficient eligible senders for suspicious-beneficiary "
            f"injection. Required: {target_count}; "
            f"Available: {len(eligible_users)}. "
            "Inspect beneficiary ownership and status distribution."
        )

    # 8. Select distinct senders.
    selected_users = rng.choice(
        np.asarray(eligible_users, dtype=object),
        size=target_count,
        replace=False,
    )

    injected_indices = []
    injection_details = []

    # 9. Inject suspicious-beneficiary transactions.
    for sender_id in selected_users:

        sender_options = eligible_options[sender_id]

        option_index = int(
            rng.integers(0, len(sender_options))
        )

        transaction_index, candidates = sender_options[option_index]

        candidate_position = int(
            rng.integers(0, len(candidates))
        )

        selected_beneficiary = candidates.iloc[candidate_position]

        original_beneficiary_id = result.at[
            transaction_index, "beneficiary_id"
        ]

        original_receiver_account = result.at[
            transaction_index, "receiver_account_id"
        ]

        new_beneficiary_id = selected_beneficiary["beneficiary_id"]
        new_receiver_account = selected_beneficiary["receiver_account_id"]
        beneficiary_status = selected_beneficiary["beneficiary_status"]

        # Modify beneficiary and its matching receiver account.
        result.at[
            transaction_index, "beneficiary_id"
        ] = new_beneficiary_id

        result.at[
            transaction_index, "receiver_account_id"
        ] = new_receiver_account

        # Apply ground-truth labels.
        result.at[
            transaction_index, "is_fraud"
        ] = 1

        result.at[
            transaction_index, "fraud_scenario"
        ] = "suspicious_beneficiary"

        result.at[
            transaction_index, "fraud_reason"
        ] = (
            f"Transaction directed to non-active beneficiary "
            f"{new_beneficiary_id} "
            f"(status: {beneficiary_status})"
        )

        injected_indices.append(transaction_index)

        injection_details.append({
            "sender_user_id": str(sender_id),
            "transaction_id": str(
                result.at[transaction_index, "transaction_id"]
            ),
            "original_beneficiary_id": str(original_beneficiary_id),
            "injected_beneficiary_id": str(new_beneficiary_id),
            "original_receiver_account": str(
                original_receiver_account
            ),
            "injected_receiver_account": str(new_receiver_account),
            "beneficiary_status": str(beneficiary_status),
        })

    # 10. Validate beneficiary ownership and relationships.
    injected_transactions = result.loc[
        injected_indices,
        [
            "sender_user_id",
            "beneficiary_id",
            "receiver_account_id",
            "is_fraud",
            "fraud_scenario",
        ],
    ]

    ownership_check = injected_transactions.merge(
        beneficiaries[
            [
                "beneficiary_id",
                "sender_user_id",
                "receiver_account_id",
                "beneficiary_status",
            ]
        ],
        on="beneficiary_id",
        how="left",
        suffixes=("_transaction", "_beneficiary"),
        validate="many_to_one",
    )

    if ownership_check["sender_user_id_beneficiary"].isna().any():
        raise AssertionError(
            "Injected beneficiary reference does not exist."
        )

    if not (
        ownership_check["sender_user_id_transaction"]
        == ownership_check["sender_user_id_beneficiary"]
    ).all():
        raise AssertionError(
            "Injected beneficiary belongs to another sender."
        )

    if not (
        ownership_check["receiver_account_id_transaction"]
        == ownership_check["receiver_account_id_beneficiary"]
    ).all():
        raise AssertionError(
            "Beneficiary and receiver account relationship is invalid."
        )

    normalized_status = (
        ownership_check["beneficiary_status"]
        .astype(str)
        .str.strip()
        .str.upper()
    )

    if not (normalized_status != "ACTIVE").all():
        raise AssertionError(
            "An active beneficiary was incorrectly selected."
        )

    if not (
        ownership_check["fraud_scenario"]
        == "suspicious_beneficiary"
    ).all():
        raise AssertionError(
            "Incorrect suspicious-beneficiary fraud labels."
        )

    if not (
        ownership_check["is_fraud"] == 1
    ).all():
        raise AssertionError(
            "Suspicious-beneficiary transactions are not labelled as fraud."
        )

    if len(injected_indices) != target_count:
        raise AssertionError(
            "Suspicious-beneficiary injection count does not match target."
        )

    result["is_fraud"] = result["is_fraud"].astype("int8")

    # 11. Generate metadata.
    status_distribution = (
        normalized_status.value_counts().to_dict()
    )

    metadata = {
        "scenario": "suspicious_beneficiary",
        "enabled": True,
        "target_transactions": target_count,
        "injected_transactions": len(injected_indices),
        "selected_users": len(selected_users),
        "suspicious_beneficiary_statuses": status_distribution,
        "beneficiary_ownership_validated": True,
        "receiver_account_relationship_validated": True,
        "fraud_ratio": len(injected_indices) / len(result),
        "injection_details": injection_details,
    }

    return result, metadata
