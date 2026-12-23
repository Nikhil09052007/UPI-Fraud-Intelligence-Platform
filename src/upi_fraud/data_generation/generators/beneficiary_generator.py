
import numpy as np
import pandas as pd


def generate_beneficiaries(
    users: pd.DataFrame,
    accounts: pd.DataFrame,
    config: dict,
    rng: np.random.Generator,
) -> pd.DataFrame:

    # 1. Read configuration
    settings = config["entities"]["beneficiaries"]

    total_beneficiaries = settings["count"]
    max_per_user = settings["max_per_user"]

    # 2. Validate input datasets
    if users.empty:
        raise ValueError("Users dataset cannot be empty.")

    if accounts.empty:
        raise ValueError("Accounts dataset cannot be empty.")

    if total_beneficiaries <= 0:
        raise ValueError("Beneficiary count must be positive.")

    if max_per_user <= 0:
        raise ValueError("max_per_user must be positive.")

    user_ids = users["user_id"].to_numpy()

    # 3. Create account lookup by owner
    accounts_by_user = {
        user_id: group["account_id"].to_numpy()
        for user_id, group in accounts.groupby("user_id")
    }

    # 4. Identify eligible sender users
    eligible_users = [
        user_id
        for user_id in user_ids
        if len(accounts_by_user) > 1
    ]

    if not eligible_users:
        raise ValueError("No eligible sender users found.")

    # 5. Generate beneficiary relationships
    beneficiary_records = []

    sender_counts = {
        user_id: 0
        for user_id in user_ids
    }

    attempts = 0
    max_attempts = total_beneficiaries * 100

    while len(beneficiary_records) < total_beneficiaries:

        attempts += 1

        if attempts > max_attempts:
            raise ValueError(
                "Unable to generate beneficiary relationships "
                "within the configured constraints."
            )

        sender_user_id = rng.choice(eligible_users)

        if sender_counts[sender_user_id] >= max_per_user:
            continue

        # Find receiver accounts owned by someone else
        receiver_candidates = accounts[
            accounts["user_id"] != sender_user_id
        ]["account_id"].to_numpy()

        receiver_account_id = rng.choice(receiver_candidates)

        # Avoid duplicate saved relationships
        relationship = (
            sender_user_id,
            receiver_account_id,
        )

        existing_relationships = {
            (
                record["sender_user_id"],
                record["receiver_account_id"],
            )
            for record in beneficiary_records
        }

        if relationship in existing_relationships:
            continue

        beneficiary_records.append(
            {
                "beneficiary_id": (
                    f"BEN{len(beneficiary_records) + 1:06d}"
                ),
                "sender_user_id": sender_user_id,
                "receiver_account_id": receiver_account_id,
                "beneficiary_status": rng.choice(
                    ["ACTIVE", "INACTIVE", "BLOCKED"],
                    p=[0.90, 0.08, 0.02],
                ),
            }
        )

        sender_counts[sender_user_id] += 1

    beneficiaries = pd.DataFrame(beneficiary_records)

    return beneficiaries
