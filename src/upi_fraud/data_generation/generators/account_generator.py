"""Account generator."""

import numpy as np
import pandas as pd


BANKS = [
    "State Bank of India",
    "HDFC Bank",
    "ICICI Bank",
    "Axis Bank",
    "Punjab National Bank",
    "Bank of Baroda",
    "Kotak Mahindra Bank",
    "Canara Bank",
]

ACCOUNT_TYPES = [
    "SAVINGS",
    "CURRENT",
]


def generate_accounts(
    users: pd.DataFrame,
    config: dict,
    rng: np.random.Generator,
) -> pd.DataFrame:
    """
    Generate synthetic bank accounts linked to existing users.
    """

    # 1. Read configuration
    account_config = config["entities"]["accounts"]

    total_accounts = account_config["count"]

    min_accounts = account_config["accounts_per_user"]["min"]
    max_accounts = account_config["accounts_per_user"]["max"]

    user_ids = users["user_id"].to_numpy()
    user_count = len(user_ids)

    # 2. Validate inputs
    if user_count == 0:
        raise ValueError("Cannot generate accounts without users.")

    if total_accounts < user_count * min_accounts:
        raise ValueError(
            "Account count is too low to satisfy minimum accounts per user."
        )

    if total_accounts > user_count * max_accounts:
        raise ValueError(
            "Account count exceeds maximum accounts per user."
        )

    # 3. Allocate accounts to users
    accounts_per_user = np.full(
        user_count,
        min_accounts,
        dtype=int,
    )

    remaining_accounts = total_accounts - accounts_per_user.sum()

    while remaining_accounts > 0:
        eligible_users = np.where(
            accounts_per_user < max_accounts
        )[0]

        selected_user = rng.choice(eligible_users)

        accounts_per_user[selected_user] += 1
        remaining_accounts -= 1

    # 4. Map users to accounts
    account_user_ids = np.repeat(
        user_ids,
        accounts_per_user,
    )

    # 5. Generate account IDs
    account_ids = [
        f"ACC{i:06d}"
        for i in range(1, total_accounts + 1)
    ]

    # 6. Generate account attributes
    banks = rng.choice(
        BANKS,
        size=total_accounts,
    )

    account_types = rng.choice(
        ACCOUNT_TYPES,
        size=total_accounts,
        p=[0.85, 0.15],
    )

    account_statuses = rng.choice(
        ["ACTIVE", "INACTIVE", "BLOCKED"],
        size=total_accounts,
        p=[0.95, 0.04, 0.01],
    )

    # 7. Create DataFrame
    accounts = pd.DataFrame(
        {
            "account_id": account_ids,
            "user_id": account_user_ids,
            "bank_name": banks,
            "account_type": account_types,
            "account_status": account_statuses,
        }
    )

    return accounts
