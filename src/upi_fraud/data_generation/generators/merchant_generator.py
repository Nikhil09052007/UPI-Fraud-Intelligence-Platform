"""Merchant generator."""

import numpy as np
import pandas as pd


MERCHANT_CATEGORIES = [
    "GROCERY",
    "FOOD_AND_BEVERAGE",
    "FUEL",
    "E_COMMERCE",
    "ELECTRONICS",
    "HEALTHCARE",
    "TRAVEL",
    "EDUCATION",
    "CLOTHING",
    "UTILITIES",
]

MERCHANT_TYPES = [
    "SMALL",
    "MEDIUM",
    "LARGE",
]

MERCHANT_NAMES = [
    "Fresh Mart",
    "City Grocery",
    "Quick Basket",
    "Daily Needs",
    "Urban Cafe",
    "Food Junction",
    "Metro Electronics",
    "Digital World",
    "Health Plus",
    "Smart Pharmacy",
    "Style Hub",
    "Fashion Point",
    "Fuel Station",
    "Travel Desk",
    "Book Corner",
    "Learning Point",
    "Power Services",
    "City Utilities",
]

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


def generate_merchants(
    config: dict,
    rng: np.random.Generator,
) -> pd.DataFrame:

    # 1. Read configuration
    settings = config["entities"]["merchants"]
    count = settings["count"]

    # 2. Validate configuration
    if count <= 0:
        raise ValueError("Merchant count must be greater than zero.")

    # 3. Generate unique merchant IDs
    merchant_ids = [
        f"MER{i:06d}"
        for i in range(1, count + 1)
    ]

    # 4. Generate merchant names
    merchant_names = rng.choice(
        MERCHANT_NAMES,
        size=count,
    )

    # 5. Generate merchant categories
    categories = rng.choice(
        MERCHANT_CATEGORIES,
        size=count,
    )

    # 6. Generate locations
    location_indices = rng.integers(
        0,
        len(LOCATIONS),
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

    # 7. Generate merchant types
    merchant_types = rng.choice(
        MERCHANT_TYPES,
        size=count,
        p=[0.70, 0.25, 0.05],
    )

    # 8. Generate merchant statuses
    merchant_statuses = rng.choice(
        ["ACTIVE", "INACTIVE", "BLOCKED"],
        size=count,
        p=[0.95, 0.04, 0.01],
    )

    # 9. Generate registration dates
    start_date = np.datetime64("2023-01-01", "D")
    end_date = np.datetime64("2025-12-31", "D")

    start_day = start_date.astype("int64")
    end_day = (end_date + np.timedelta64(1, "D")).astype("int64")

    registration_dates = pd.to_datetime(
        rng.integers(
            start_day,
            end_day,
            size=count,
        ).astype("datetime64[D]")
    )

    # 10. Create DataFrame
    merchants = pd.DataFrame(
        {
            "merchant_id": merchant_ids,
            "merchant_name": merchant_names,
            "merchant_category": categories,
            "city": cities,
            "state": states,
            "merchant_type": merchant_types,
            "merchant_status": merchant_statuses,
            "registration_date": registration_dates,
        }
    )

    return merchants
