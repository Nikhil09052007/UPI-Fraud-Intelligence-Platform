
# Generator scripts for synthetic data generation in UPI fraud detection context.
# Connects all individual entity and transaction generators.

from pathlib import Path
from datetime import datetime, timezone
import json

import yaml
import numpy as np

from .fraud_scenario_injector import (
    inject_high_velocity_fraud,
    inject_unusual_amount_fraud,
    inject_unusual_device_fraud,
    inject_unusual_timing_fraud,
    inject_suspicious_beneficiary_fraud,
)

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


def generate_all_data(
    config_path: str = "configs/data_generation.yaml",
):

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

    # Preserve original transactions before fraud injection.
    base_transactions = transactions.copy(deep=True)

    # 5. Inject high-velocity fraud
    print("\nInjecting high-velocity fraud...")

    transactions, high_velocity_metadata = inject_high_velocity_fraud(
        transactions=transactions,
        config=config,
        rng=rng,
    )

    print("\nHigh-velocity fraud injection results:")
    print(high_velocity_metadata)



    print("\nInjecting unusual-amount fraud...")

    transactions, unusual_amount_metadata = inject_unusual_amount_fraud(
        transactions=transactions,
        config=config,
        rng=rng,
    )

    print("\nUnusual-amount fraud injection results:")
    print({
        key: value
        for key, value in unusual_amount_metadata.items()
        if key != "baseline_details"
    })


    print("\nInjecting unusual-device fraud...")

    transactions, unusual_device_metadata = (
        inject_unusual_device_fraud(
            transactions=transactions,
            devices=devices,
            config=config,
            rng=rng,
        )
    )

    print("\nUnusual-device fraud injection results:")

    print({
        key: value
        for key, value in unusual_device_metadata.items()
        if key != "injection_details"
    })


    print("\nInjecting unusual-timing fraud...")

    transactions, unusual_timing_metadata = (
        inject_unusual_timing_fraud(
            transactions=transactions,
            config=config,
            rng=rng,
        )
    )

    print("\nUnusual-timing fraud injection results:")

    print({
        key: value
        for key, value in unusual_timing_metadata.items()
        if key != "injection_details"
    })


    print("\nInjecting suspicious-beneficiary fraud...")

    transactions, suspicious_beneficiary_metadata = (
        inject_suspicious_beneficiary_fraud(
            transactions=transactions,
            beneficiaries=beneficiaries,
            config=config,
            rng=rng,
        )
    )

    print("\nSuspicious-beneficiary fraud injection results:")

    print({
        key: value
        for key, value in suspicious_beneficiary_metadata.items()
        if key != "injection_details"
    })



    # 6. Validate transaction integrity after injection
    print("\nRevalidating transactions after fraud injection...")

    validate_transactions(
        transactions,
        users,
        accounts,
        devices,
        merchants,
        beneficiaries,
        config,
    )

    # 7. Export datasets
    datasets = {
    "users": users,
    "accounts": accounts,
    "devices": devices,
    "merchants": merchants,
    "beneficiaries": beneficiaries,
    "transactions_base": base_transactions,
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

    # 8. Save generation metadata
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

            "fraud_injection": {
                "high_velocity": high_velocity_metadata,
                "unusual_amount": unusual_amount_metadata,
                "unusual_device": unusual_device_metadata,
                "unusual_timing": unusual_timing_metadata,
                "suspicious_beneficiary": suspicious_beneficiary_metadata,
            },
        }

        with open(
            output_directory / "generation_metadata.json",
            "w",
            encoding="utf-8",
        ) as file:
            json.dump(metadata, file, indent=4)

    print(
        "\nAll datasets generated, validated and exported successfully."
    )

    return datasets


if __name__ == "__main__":
    generate_all_data()

