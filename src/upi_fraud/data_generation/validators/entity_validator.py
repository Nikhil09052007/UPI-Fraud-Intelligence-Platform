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
