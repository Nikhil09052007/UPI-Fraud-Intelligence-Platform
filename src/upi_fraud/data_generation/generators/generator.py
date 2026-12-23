# Generator scripts for synthetic data generation in UPI fraud detection context.
# This will connect all the individual generators for users, accounts, devices, merchants, beneficiaries, and transactions.


from pathlib import Path
from datetime import datetime, timezone

import json
import yaml
import numpy as np

from src.upi_fraud.data_generation.generators.user_generator import (
    generate_users,
)
from src.upi_fraud.data_generation.generators.account_generator import (
    generate_accounts,
)
from src.upi_fraud.data_generation.generators.device_generator import (
    generate_devices,
)
from src.upi_fraud.data_generation.generators.merchant_generator import (
    generate_merchants,
)
from src.upi_fraud.data_generation.generators.beneficiary_generator import (
    generate_beneficiaries,
)
from src.upi_fraud.data_generation.generators.transaction_generator import (
    generate_transactions,
)

from src.upi_fraud.data_generation.validators.entity_validator import (
    validate_users,
    validate_accounts,
    validate_devices,
    validate_merchants,
    validate_beneficiaries,
    validate_transactions,
)


def load_config(config_path: str) -> dict:
    """Load data-generation configuration from YAML."""

    with open(config_path, "r", encoding="utf-8") as file:
        return yaml.safe_load(file)


def export_dataframe(
    dataframe,
    name: str,
    output_directory: Path,
    formats: list,
):
    """Export a DataFrame in configured formats."""

    for file_format in formats:

        if file_format == "csv":
            dataframe.to_csv(
                output_directory / f"{name}.csv",
                index=False,
            )

        elif file_format == "parquet":
            dataframe.to_parquet(
                output_directory / f"{name}.parquet",
                index=False,
            )

        else:
            raise ValueError(
                f"Unsupported output format: {file_format}"
            )


def generate_all_data(config_path: str = "configs/data_generation.yaml"):

    # 1. Load configuration
    config = load_config(config_path)

    # 2. Initialize reproducible random generator
    seed = config["generation"]["random_seed"]
    rng = np.random.default_rng(seed)

    # 3. Prepare output directory
    output_directory = Path(
        config["generation"]["output_directory"]
    )
    output_directory.mkdir(parents=True, exist_ok=True)

    formats = config["generation"]["output_format"]

    # 4. Generate entities
    print("\nGenerating users...")
    users = generate_users(config, rng)
    validate_users(users, config)

    print("Generating accounts...")
    accounts = generate_accounts(users, config, rng)
    validate_accounts(accounts, users, config)

    print("Generating devices...")
    devices = generate_devices(users, config, rng)
    validate_devices(devices, users, config)

    print("Generating merchants...")
    merchants = generate_merchants(config, rng)
    validate_merchants(merchants, config)

    print("Generating beneficiaries...")
    beneficiaries = generate_beneficiaries(
        users, accounts, config, rng
    )
    validate_beneficiaries(
        beneficiaries, users, accounts, config
    )

    print("Generating transactions...")
    transactions = generate_transactions(
        users,
        accounts,
        devices,
        merchants,
        beneficiaries,
        config,
        rng,
    )
    validate_transactions(
        transactions,
        users,
        accounts,
        devices,
        merchants,
        beneficiaries,
        config,
    )

    # 5. Export datasets
    datasets = {
        "users": users,
        "accounts": accounts,
        "devices": devices,
        "merchants": merchants,
        "beneficiaries": beneficiaries,
        "transactions": transactions,
    }

    print("\nExporting datasets...")

    for name, dataframe in datasets.items():
        export_dataframe(
            dataframe,
            name,
            output_directory,
            formats,
        )
        print(f"Exported {name}: {len(dataframe)} records")

    # 6. Save generation metadata
    if config.get("export", {}).get(
        "save_generation_metadata", True
    ):
        metadata = {
            "project": config["project"]["name"],
            "generated_at": datetime.now(
                timezone.utc
            ).isoformat(),
            "random_seed": seed,
            "datasets": {
                name: {
                    "rows": len(dataframe),
                    "columns": list(dataframe.columns),
                }
                for name, dataframe in datasets.items()
            },
        }

        with open(
            output_directory / "generation_metadata.json",
            "w",
            encoding="utf-8",
        ) as file:
            json.dump(metadata, file, indent=4)

    print("\nAll datasets generated, validated and exported successfully.")

    return datasets


if __name__ == "__main__":
    generate_all_data()
