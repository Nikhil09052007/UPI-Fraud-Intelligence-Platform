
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
