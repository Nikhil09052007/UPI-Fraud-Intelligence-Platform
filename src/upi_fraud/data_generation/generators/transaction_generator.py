
"""Transaction generator."""

import numpy as np
import pandas as pd


def generate_transactions(
    users: pd.DataFrame,
    accounts: pd.DataFrame,
    devices: pd.DataFrame,
    merchants: pd.DataFrame,
    beneficiaries: pd.DataFrame,
    config: dict,
    rng: np.random.Generator,
) -> pd.DataFrame:
    """
    Generate synthetic UPI transactions.

    P2P: Person-to-Person payment.
    P2M: Person-to-Merchant payment.
    """

    settings = config["transactions"]

    total_count = settings["total_count"]
    transaction_types = settings["types"]
    amount_settings = settings["amount"]
    status_settings = settings["status"]
    payment_channels = settings["payment_channels"]
    date_settings = settings["date_range"]

    # --------------------------------------------------
    # 1. Prepare eligible accounts and devices
    # --------------------------------------------------

    active_accounts = accounts[
        accounts["account_status"] == "ACTIVE"
    ].copy()

    if active_accounts.empty:
        active_accounts = accounts.copy()

    available_devices = devices[
        devices["device_status"] != "BLOCKED"
    ].copy()

    if available_devices.empty:
        available_devices = devices.copy()

    accounts_by_user = {
        user_id: group["account_id"].tolist()
        for user_id, group in active_accounts.groupby("user_id")
    }

    devices_by_user = {
        user_id: group["device_id"].tolist()
        for user_id, group in available_devices.groupby("user_id")
    }

    eligible_users = [
        user_id
        for user_id in accounts_by_user
        if user_id in devices_by_user
    ]

    if not eligible_users:
        raise ValueError(
            "No users have both an eligible account and device."
        )

    # --------------------------------------------------
    # 2. Prepare active beneficiary relationships
    # --------------------------------------------------

    active_beneficiaries = beneficiaries[
        beneficiaries["beneficiary_status"] == "ACTIVE"
    ].copy()

    beneficiaries_by_user = {
        user_id: group[
            ["beneficiary_id", "receiver_account_id"]
        ].values.tolist()
        for user_id, group in active_beneficiaries.groupby(
            "sender_user_id"
        )
    }

    # --------------------------------------------------
    # 3. Prepare transaction distributions
    # --------------------------------------------------

    type_names = list(transaction_types.keys())
    type_probabilities = np.array(
        list(transaction_types.values()), dtype=float
    )

    status_names = list(status_settings.keys())
    status_probabilities = np.array(
        list(status_settings.values()), dtype=float
    )

    if not np.isclose(type_probabilities.sum(), 1.0):
        raise ValueError(
            "Transaction type probabilities must sum to 1."
        )

    if not np.isclose(status_probabilities.sum(), 1.0):
        raise ValueError(
            "Transaction status probabilities must sum to 1."
        )

    if (
        (type_probabilities < 0).any()
        or (status_probabilities < 0).any()
    ):
        raise ValueError(
            "Transaction probabilities cannot be negative."
        )

    # --------------------------------------------------
    # 4. Generate transaction-level attributes
    # --------------------------------------------------

    selected_users = rng.choice(
        eligible_users,
        size=total_count,
        replace=True,
    )

    selected_types = rng.choice(
        type_names,
        size=total_count,
        p=type_probabilities,
    )

    selected_statuses = rng.choice(
        status_names,
        size=total_count,
        p=status_probabilities,
    )

    selected_channels = rng.choice(
        payment_channels,
        size=total_count,
    )

    minimum_amount = amount_settings["min"]
    maximum_amount = amount_settings["max"]

    if minimum_amount <= 0 or maximum_amount < minimum_amount:
        raise ValueError("Invalid transaction amount range.")

    amounts = rng.lognormal(
        mean=np.log(1000),
        sigma=1.2,
        size=total_count,
    )

    amounts = np.clip(
        amounts,
        minimum_amount,
        maximum_amount,
    ).round(2)

    # Generate timestamps within the configured date range.
    start_date = pd.Timestamp(date_settings["start"])
    end_date = (
        pd.Timestamp(date_settings["end"])
        + pd.Timedelta(days=1)
    )

    if start_date >= end_date:
        raise ValueError("Invalid transaction date range.")

    start_seconds = int(start_date.timestamp())
    end_seconds = int(end_date.timestamp())

    timestamps = pd.to_datetime(
        rng.integers(
            start_seconds,
            end_seconds,
            size=total_count,
        ),
        unit="s",
    )

    # --------------------------------------------------
    # 5. Generate transaction records and relationships
    # --------------------------------------------------

    transaction_records = []

    for index in range(total_count):

        sender_user_id = selected_users[index]

        sender_account_id = rng.choice(
            accounts_by_user[sender_user_id]
        )

        device_id = rng.choice(
            devices_by_user[sender_user_id]
        )

        # Normalize transaction type to uppercase.
        transaction_type = (
            str(selected_types[index]).strip().upper()
        )

        receiver_account_id = None
        beneficiary_id = None
        merchant_id = None

        if transaction_type == "P2P":

            saved_beneficiaries = beneficiaries_by_user.get(
                sender_user_id, []
            )

            if saved_beneficiaries:

                beneficiary_id, receiver_account_id = (
                    saved_beneficiaries[
                        rng.integers(
                            0, len(saved_beneficiaries)
                        )
                    ]
                )

            else:
                # Fallback for users without an active saved beneficiary.
                other_accounts = active_accounts[
                    active_accounts["user_id"] != sender_user_id
                ]

                if other_accounts.empty:
                    raise ValueError(
                        "No receiver accounts available "
                        "for P2P transactions."
                    )

                receiver_account_id = rng.choice(
                    other_accounts["account_id"].to_numpy()
                )

        elif transaction_type == "P2M":

            merchant_id = rng.choice(
                merchants["merchant_id"].to_numpy()
            )

        else:
            raise ValueError(
                f"Unsupported transaction type: {transaction_type}"
            )

        # Append one completed transaction record.
        transaction_records.append({
            "transaction_id": f"TXN{index + 1:08d}",
            "sender_user_id": sender_user_id,
            "sender_account_id": sender_account_id,
            "receiver_account_id": receiver_account_id,
            "beneficiary_id": beneficiary_id,
            "merchant_id": merchant_id,
            "device_id": device_id,
            "transaction_type": transaction_type,
            "amount": amounts[index],
            "timestamp": timestamps[index],
            "payment_channel": selected_channels[index],
            "transaction_status": selected_statuses[index],
        })

    transactions = pd.DataFrame(transaction_records)

    return transactions
