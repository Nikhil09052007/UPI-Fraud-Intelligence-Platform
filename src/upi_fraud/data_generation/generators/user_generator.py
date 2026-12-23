"""User generator."""
from datetime import date

import numpy as np
import pandas as pd


# Synthetic Indian city-state combinations.
LOCATIONS = [
    ("Lucknow", "Uttar Pradesh"),
    ("Varanasi", "Uttar Pradesh"),
    ("Delhi", "Delhi"),
    ("Mumbai", "Maharashtra"),
    ("Pune", "Maharashtra"),
    ("Bengaluru", "Karnataka"),
    ("Chennai", "Tamil Nadu"),
    ("Hyderabad", "Telangana"),
    ("Kolkata", "West Bengal"),
    ("Jaipur", "Rajasthan"),
    ("Bhopal", "Madhya Pradesh"),
    ("Indore", "Madhya Pradesh"),
    ("Patna", "Bihar"),
    ("Ranchi", "Jharkhand"),
    ("Ahmedabad", "Gujarat"),
    ("Surat", "Gujarat"),
    ("Kochi", "Kerala"),
    ("Chandigarh", "Chandigarh"),
]


def generate_users(
    config: dict,
    rng: np.random.Generator,
) -> pd.DataFrame:
    """
    Generate synthetic UPI users using the supplied configuration
    and random number generator.
    """

    # 1. Read user-generation settings
    user_config = config["entities"]["users"]

    count = user_config["count"]
    min_age = user_config["min_age"]
    max_age = user_config["max_age"]

    registration_start = np.datetime64(
        user_config["registration_start"], "D"
    )

    registration_end = np.datetime64(
        user_config["registration_end"], "D"
    )

    # 2. Validate configuration
    if count <= 0:
        raise ValueError("User count must be greater than zero.")

    if min_age > max_age:
        raise ValueError("min_age cannot be greater than max_age.")

    if registration_start > registration_end:
        raise ValueError(
            "registration_start cannot be after registration_end."
        )

    # 3. Generate unique user IDs
    user_ids = [
        f"USR{i:06d}"
        for i in range(1, count + 1)
    ]

    # 4. Generate user ages
    ages = rng.integers(
        low=min_age,
        high=max_age + 1,
        size=count,
    )

    # 5. Generate city and state combinations
    location_indices = rng.integers(
        low=0,
        high=len(LOCATIONS),
        size=count,
    )

    cities = [
        LOCATIONS[index][0]
        for index in location_indices
    ]

    states = [
        LOCATIONS[index][1]
        for index in location_indices
    ]

    # 6. Generate registration dates
    # The upper boundary is exclusive, so add one day.
    start_day = registration_start.astype("int64")

    end_day = (
        registration_end + np.timedelta64(1, "D")
    ).astype("int64")

    registration_dates = rng.integers(
        low=start_day,
        high=end_day,
        size=count,
    ).astype("datetime64[D]")

    # 7. Combine generated attributes into a DataFrame
    users = pd.DataFrame(
        {
            "user_id": user_ids,
            "age": ages,
            "city": cities,
            "state": states,
            "registration_date": pd.to_datetime(
                registration_dates
            ),
        }
    )

    return users