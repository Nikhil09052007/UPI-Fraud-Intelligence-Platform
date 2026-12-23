"""Device generator."""

import numpy as np
import pandas as pd


DEVICE_MODELS = {
    "Android": [
        "Samsung Galaxy",
        "OnePlus",
        "Google Pixel",
        "Xiaomi",
        "Realme",
        "Vivo",
    ],
    "iOS": [
        "iPhone 14",
        "iPhone 15",
        "iPhone 16",
    ],
}

DEVICE_STATUSES = [
    "TRUSTED",
    "UNVERIFIED",
    "BLOCKED",
]


def generate_devices(
    users: pd.DataFrame,
    config: dict,
    rng: np.random.Generator,
) -> pd.DataFrame:

    # 1. Read configuration
    settings = config["entities"]["devices"]

    total_devices = settings["count"]

    min_devices = settings["devices_per_user"]["min"]
    max_devices = settings["devices_per_user"]["max"]

    user_ids = users["user_id"].to_numpy()
    user_count = len(user_ids)

    # 2. Validate generation constraints
    if user_count == 0:
        raise ValueError("Cannot generate devices without users.")

    if total_devices < user_count * min_devices:
        raise ValueError("Device count is below the minimum requirement.")

    if total_devices > user_count * max_devices:
        raise ValueError("Device count exceeds the maximum requirement.")

    # 3. Allocate devices to users
    devices_per_user = np.full(
        user_count,
        min_devices,
        dtype=int,
    )

    remaining = total_devices - devices_per_user.sum()

    while remaining > 0:
        eligible_users = np.where(
            devices_per_user < max_devices
        )[0]

        selected_user = rng.choice(eligible_users)

        devices_per_user[selected_user] += 1
        remaining -= 1

    # 4. Assign user IDs to devices
    device_user_ids = np.repeat(
        user_ids,
        devices_per_user,
    )

    # 5. Generate unique device IDs
    device_ids = [
        f"DEV{i:06d}"
        for i in range(1, total_devices + 1)
    ]

    # 6. Generate operating systems
    operating_systems = rng.choice(
        ["Android", "iOS"],
        size=total_devices,
        p=[0.85, 0.15],
    )

    # 7. Generate device models
    device_models = [
        rng.choice(DEVICE_MODELS[os])
        for os in operating_systems
    ]

    # 8. Generate device statuses
    device_statuses = rng.choice(
        DEVICE_STATUSES,
        size=total_devices,
        p=[0.80, 0.15, 0.05],
    )

    # 9. Generate device registration dates
    registration_dates = pd.to_datetime(
        [
            users.loc[
                users["user_id"] == user_id,
                "registration_date",
            ].iloc[0]
            + pd.Timedelta(days=int(rng.integers(0, 365)))
            for user_id in device_user_ids
        ]
    )

    # 10. Create DataFrame
    devices = pd.DataFrame(
        {
            "device_id": device_ids,
            "user_id": device_user_ids,
            "operating_system": operating_systems,
            "device_model": device_models,
            "device_status": device_statuses,
            "registration_date": registration_dates,
        }
    )

    return devices
