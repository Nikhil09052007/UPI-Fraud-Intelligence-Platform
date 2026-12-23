import pandas as pd

# user validation function

def validate_users(users: pd.DataFrame, config: dict) -> None:

    settings = config["entities"]["users"]

    # Check 1: Dataset should not be empty
    assert not users.empty, "Users dataset is empty."

    # Check 2: User IDs must be unique
    assert users["user_id"].is_unique, "Duplicate user IDs found."

    # Check 3: Generated record count must match configuration
    assert len(users) == settings["count"], "Incorrect user count."

    # Check 4: Ages must be within configured limits
    assert users["age"].between(
        settings["min_age"],
        settings["max_age"],
    ).all(), "Invalid user ages."

    # Check 5: City and state must not be missing
    assert users["city"].notna().all(), "Missing city values."
    assert users["state"].notna().all(), "Missing state values."

    # Check 6: Registration dates must not be missing
    assert users["registration_date"].notna().all(), (
        "Missing registration dates."
    )

    print("Users validation: PASSED")



    # Account Validation function


def validate_accounts(
    accounts: pd.DataFrame,
    users: pd.DataFrame,
    config: dict,
) -> None:

    settings = config["entities"]["accounts"]

    # 1. Dataset must not be empty
    assert not accounts.empty, "Accounts dataset is empty."

    # 2. Account IDs must be unique
    assert accounts["account_id"].is_unique, (
        "Duplicate account IDs found."
    )

    # 3. Record count must match configuration
    assert len(accounts) == settings["count"], (
        "Incorrect account count."
    )

    # 4. Every account must reference an existing user
    assert accounts["user_id"].isin(
        users["user_id"]
    ).all(), "Invalid user references found."

    # 5. Validate account types
    assert accounts["account_type"].isin(
        ["SAVINGS", "CURRENT"]
    ).all(), "Invalid account types."

    # 6. Validate account statuses
    assert accounts["account_status"].isin(
        ["ACTIVE", "INACTIVE", "BLOCKED"]
    ).all(), "Invalid account statuses."

    # 7. Validate accounts per user
    account_counts = accounts.groupby("user_id").size()

    limits = settings["accounts_per_user"]

    assert users["user_id"].isin(account_counts.index).all(), (
        "Some users do not have accounts."
    )

    assert account_counts.between(
        limits["min"],
        limits["max"],
    ).all(), "Account allocation outside configured limits."

    print("Accounts validation: PASSED")


# Device Validation function


def validate_devices(
    devices: pd.DataFrame,
    users: pd.DataFrame,
    config: dict,
) -> None:

    settings = config["entities"]["devices"]

    assert not devices.empty, "Devices dataset is empty."

    assert devices["device_id"].is_unique, (
        "Duplicate device IDs found."
    )

    assert len(devices) == settings["count"], (
        "Incorrect device count."
    )

    assert devices["user_id"].isin(
        users["user_id"]
    ).all(), "Invalid user references."

    assert devices["operating_system"].isin(
        ["Android", "iOS"]
    ).all(), "Invalid operating systems."

    assert devices["device_status"].isin(
        ["TRUSTED", "UNVERIFIED", "BLOCKED"]
    ).all(), "Invalid device statuses."

    assert devices["device_model"].notna().all(), (
        "Missing device models."
    )

    device_counts = devices.groupby("user_id").size()

    limits = settings["devices_per_user"]

    assert users["user_id"].isin(device_counts.index).all(), (
        "Some users have no devices."
    )

    assert device_counts.between(
        limits["min"],
        limits["max"],
    ).all(), "Device allocation outside configured limits."

    print("Devices validation: PASSED")


# Merchant Validation function

from src.upi_fraud.data_generation.generators.merchant_generator import (
    MERCHANT_CATEGORIES,
)

def validate_merchants(
    merchants: pd.DataFrame,
    config: dict,
) -> None:

    settings = config["entities"]["merchants"]

    assert not merchants.empty, "Merchants dataset is empty."

    assert merchants["merchant_id"].is_unique, (
        "Duplicate merchant IDs found."
    )

    assert len(merchants) == settings["count"], (
        "Incorrect merchant count."
    )

    assert merchants["merchant_name"].notna().all()
    assert merchants["merchant_category"].notna().all()
    assert merchants["city"].notna().all()
    assert merchants["state"].notna().all()

    assert merchants["merchant_category"].isin(
        MERCHANT_CATEGORIES
    ).all(), "Invalid merchant categories."

    assert merchants["merchant_type"].isin(
        ["SMALL", "MEDIUM", "LARGE"]
    ).all(), "Invalid merchant types."

    assert merchants["merchant_status"].isin(
        ["ACTIVE", "INACTIVE", "BLOCKED"]
    ).all(), "Invalid merchant statuses."

    assert merchants["registration_date"].notna().all(), (
        "Missing merchant registration dates."
    )

    print("Merchants validation: PASSED")


# Beneficiary Validation function

def validate_beneficiaries(
    beneficiaries: pd.DataFrame,
    users: pd.DataFrame,
    accounts: pd.DataFrame,
    config: dict,
) -> None:

    settings = config["entities"]["beneficiaries"]

    assert not beneficiaries.empty, "Beneficiaries dataset is empty."

    assert len(beneficiaries) == settings["count"], (
        "Incorrect beneficiary count."
    )

    assert beneficiaries["beneficiary_id"].is_unique, (
        "Duplicate beneficiary IDs."
    )

    assert beneficiaries["sender_user_id"].isin(
        users["user_id"]
    ).all(), "Invalid sender user references."

    assert beneficiaries["receiver_account_id"].isin(
        accounts["account_id"]
    ).all(), "Invalid receiver account references."

    # Sender must not own the receiver account
    account_owners = accounts.set_index("account_id")["user_id"]

    receiver_owners = beneficiaries[
        "receiver_account_id"
    ].map(account_owners)

    assert (
        beneficiaries["sender_user_id"].to_numpy()
        != receiver_owners.to_numpy()
    ).all(), "Self-beneficiary relationships found."

    # Each sender-receiver relationship must be unique
    assert not beneficiaries.duplicated(
        ["sender_user_id", "receiver_account_id"]
    ).any(), "Duplicate beneficiary relationships."

    # Check maximum beneficiaries per sender
    sender_counts = beneficiaries.groupby(
        "sender_user_id"
    ).size()

    assert sender_counts.max() <= settings["max_per_user"], (
        "Maximum beneficiaries per user exceeded."
    )

    assert beneficiaries["beneficiary_status"].isin(
        ["ACTIVE", "INACTIVE", "BLOCKED"]
    ).all(), "Invalid beneficiary statuses."

    print("Beneficiaries validation: PASSED")


# Transaction Validation function


def validate_transactions(
    transactions,
    users,
    accounts,
    devices,
    merchants,
    beneficiaries,
    config,
):
    """Validate generated UPI transaction records."""

    settings = config["transactions"]
    amount_settings = settings["amount"]
    date_settings = settings["date_range"]

    # 1. Basic checks
    assert not transactions.empty, "Transactions dataset is empty."
    assert transactions["transaction_id"].is_unique, "Duplicate transaction IDs."
    assert len(transactions) == settings["total_count"], "Incorrect transaction count."

    # 2. Missing-value checks for mandatory fields
    mandatory_columns = [
        "transaction_id",
        "sender_user_id",
        "sender_account_id",
        "device_id",
        "transaction_type",
        "amount",
        "timestamp",
        "payment_channel",
        "transaction_status",
    ]

    assert not transactions[mandatory_columns].isnull().any().any(), (
        "Missing values in mandatory transaction columns."
    )

    # 3. Foreign-key checks
    assert transactions["sender_user_id"].isin(
        users["user_id"]
    ).all(), "Invalid sender user reference."

    assert transactions["sender_account_id"].isin(
        accounts["account_id"]
    ).all(), "Invalid sender account reference."

    assert transactions["device_id"].isin(
        devices["device_id"]
    ).all(), "Invalid device reference."

    # Sender account must belong to sender user.
    account_owner = accounts.set_index("account_id")["user_id"]

    expected_sender_users = transactions["sender_account_id"].map(
        account_owner
    )

    assert (
        expected_sender_users.to_numpy()
        == transactions["sender_user_id"].to_numpy()
    ).all(), "Sender account does not belong to sender user."

    # Device must belong to sender user.
    device_owner = devices.set_index("device_id")["user_id"]

    expected_device_users = transactions["device_id"].map(device_owner)

    assert (
        expected_device_users.to_numpy()
        == transactions["sender_user_id"].to_numpy()
    ).all(), "Device does not belong to sender user."

    # 4. Transaction type checks
    allowed_types = set(settings["types"].keys())

    assert transactions["transaction_type"].isin(
        allowed_types
    ).all(), "Invalid transaction type."

    # 5. P2P-specific validation
    p2p = transactions[
        transactions["transaction_type"] == "P2P"
    ]

    assert p2p["receiver_account_id"].notna().all(), (
        "P2P transactions must have receiver accounts."
    )

    assert p2p["merchant_id"].isna().all(), (
        "P2P transactions must not reference merchants."
    )

    assert p2p["receiver_account_id"].isin(
        accounts["account_id"]
    ).all(), "Invalid P2P receiver account."

    # Beneficiary is optional when a user has no saved beneficiary.
    has_beneficiary = p2p["beneficiary_id"].notna()

    beneficiary_map = beneficiaries.set_index(
        "beneficiary_id"
    )["receiver_account_id"]

    if has_beneficiary.any():
        expected_receivers = p2p.loc[
            has_beneficiary, "beneficiary_id"
        ].map(beneficiary_map)

        assert expected_receivers.notna().all(), (
            "Invalid beneficiary reference."
        )

        assert (
            expected_receivers.to_numpy()
            == p2p.loc[
                has_beneficiary, "receiver_account_id"
            ].to_numpy()
        ).all(), "Beneficiary receiver does not match transaction receiver."

    # 6. P2M-specific validation
    p2m = transactions[
        transactions["transaction_type"] == "P2M"
    ]

    assert p2m["merchant_id"].notna().all(), (
        "P2M transactions must have merchant IDs."
    )

    assert p2m["receiver_account_id"].isna().all(), (
        "P2M transactions must not have receiver accounts."
    )

    assert p2m["beneficiary_id"].isna().all(), (
        "P2M transactions must not reference beneficiaries."
    )

    assert p2m["merchant_id"].isin(
        merchants["merchant_id"]
    ).all(), "Invalid merchant reference."

    # 7. Amount validation
    assert transactions["amount"].between(
        amount_settings["min"],
        amount_settings["max"],
    ).all(), "Invalid transaction amounts."

    # 8. Status validation
    assert transactions["transaction_status"].isin(
        settings["status"].keys()
    ).all(), "Invalid transaction status."

    # 9. Payment channel validation
    assert transactions["payment_channel"].isin(
        settings["payment_channels"]
    ).all(), "Invalid payment channel."

    # 10. Timestamp validation
    timestamps = pd.to_datetime(transactions["timestamp"])

    start_date = pd.Timestamp(date_settings["start"])
    end_date = pd.Timestamp(date_settings["end"])

    assert timestamps.between(
        start_date,
        end_date + pd.Timedelta(days=1) - pd.Timedelta(nanoseconds=1),
    ).all(), "Transaction timestamp outside configured date range."

    print("Transaction validation: PASSED")
