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
