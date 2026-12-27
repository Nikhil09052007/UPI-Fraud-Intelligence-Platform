"""Exploratory analysis."""

from pathlib import Path
import json

import numpy as np
import pandas as pd
import plotly.express as px


# ---------------------------------------------------------
# 1. PROJECT PATHS
# ---------------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[3]

DATA_DIR = PROJECT_ROOT / "data" / "raw" / "generated"
OUTPUT_DIR = PROJECT_ROOT / "reports" / "phase_03"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# ---------------------------------------------------------
# 2. LOAD DATASETS
# ---------------------------------------------------------

def load_datasets():
    """Load the generated datasets required for Phase 03."""

    required_files = {
        "users": "users.csv",
        "accounts": "accounts.csv",
        "devices": "devices.csv",
        "merchants": "merchants.csv",
        "beneficiaries": "beneficiaries.csv",
        "transactions_base": "transactions_base.csv",
        "transactions": "transactions.csv",
    }

    datasets = {}

    for dataset_name, filename in required_files.items():
        file_path = DATA_DIR / filename

        if not file_path.exists():
            raise FileNotFoundError(
                f"Required dataset not found: {file_path}"
            )

        datasets[dataset_name] = pd.read_csv(file_path)

    datasets["transactions"]["timestamp"] = pd.to_datetime(
        datasets["transactions"]["timestamp"],
        errors="coerce"
    )

    datasets["transactions_base"]["timestamp"] = pd.to_datetime(
        datasets["transactions_base"]["timestamp"],
        errors="coerce"
    )

    print("All required datasets loaded successfully.")

    return datasets


# ---------------------------------------------------------
# 3. DATASET PROFILE
# ---------------------------------------------------------

def profile_datasets(datasets):
    """Generate a structural profile for every dataset."""

    profile = []

    for name, df in datasets.items():
        profile.append({
            "dataset": name,
            "rows": len(df),
            "columns": len(df.columns),
            "duplicate_rows": int(df.duplicated().sum()),
            "missing_cells": int(df.isna().sum().sum()),
            "memory_usage_mb": round(
                df.memory_usage(deep=True).sum() / (1024 ** 2), 3
            ),
        })

    profile_df = pd.DataFrame(profile)

    profile_df.to_csv(
        OUTPUT_DIR / "dataset_profile.csv",
        index=False
    )

    print("\nDATASET PROFILE")
    print(profile_df.to_string(index=False))

    return profile_df


# ---------------------------------------------------------
# 4. MISSING VALUE ANALYSIS
# ---------------------------------------------------------

def analyze_missing_values(datasets):
    """Calculate missing values by column for every dataset."""

    reports = []

    for name, df in datasets.items():
        for column in df.columns:
            missing_count = int(df[column].isna().sum())

            reports.append({
                "dataset": name,
                "column": column,
                "missing_count": missing_count,
                "missing_percentage": round(
                    (missing_count / len(df)) * 100, 3
                ) if len(df) else 0,
            })

    missing_df = pd.DataFrame(reports)

    missing_df.to_csv(
        OUTPUT_DIR / "missing_value_report.csv",
        index=False
    )

    print("\nMISSING VALUE REPORT")
    print(
        missing_df.loc[
            missing_df["missing_count"] > 0
        ].to_string(index=False)
    )

    return missing_df


def analyze_transaction_nulls_by_type(transactions):
    """
    Inspect conditional nulls separately for P2P and P2M.

    Missing merchant fields in P2P transactions and missing
    beneficiary/receiver fields in P2M transactions may be
    expected depending on the transaction schema.
    """

    columns = [
        "receiver_account_id",
        "beneficiary_id",
        "merchant_id",
    ]

    rows = []

    for transaction_type, group in transactions.groupby(
        "transaction_type", dropna=False
    ):
        for column in columns:
            rows.append({
                "transaction_type": transaction_type,
                "column": column,
                "missing_count": int(group[column].isna().sum()),
                "total_records": len(group),
                "missing_percentage": round(
                    group[column].isna().mean() * 100, 2
                ),
            })

    result = pd.DataFrame(rows)

    result.to_csv(
        OUTPUT_DIR / "conditional_transaction_nulls.csv",
        index=False
    )

    print("\nCONDITIONAL NULL ANALYSIS")
    print(result.to_string(index=False))

    return result


# ---------------------------------------------------------
# 5. TRANSACTION DATA QUALITY CHECKS
# ---------------------------------------------------------

def transaction_quality_checks(transactions):
    """Run initial transaction-level quality checks."""

    checks = {
        "total_transactions": len(transactions),
        "duplicate_transaction_ids": int(
            transactions["transaction_id"].duplicated().sum()
        ),
        "missing_transaction_ids": int(
            transactions["transaction_id"].isna().sum()
        ),
        "missing_fraud_labels": int(
            transactions["is_fraud"].isna().sum()
        ),
        "invalid_fraud_labels": int(
            (~transactions["is_fraud"].isin([0, 1])).sum()
        ),
        "negative_amounts": int(
            (transactions["amount"] < 0).sum()
        ),
        "zero_amounts": int(
            (transactions["amount"] == 0).sum()
        ),
        "invalid_timestamps": int(
            transactions["timestamp"].isna().sum()
        ),
        "missing_fraud_scenarios_for_fraud": int(
            transactions.loc[
                transactions["is_fraud"] == 1,
                "fraud_scenario"
            ].isna().sum()
        ),
        "fraud_scenarios_on_legitimate_records": int(
            (
                (transactions["is_fraud"] == 0)
                & transactions["fraud_scenario"].notna()
            ).sum()
        ),
    }

    quality_df = pd.DataFrame(
        list(checks.items()),
        columns=["check", "value"]
    )

    quality_df.to_csv(
        OUTPUT_DIR / "transaction_quality_checks.csv",
        index=False
    )

    print("\nTRANSACTION QUALITY CHECKS")

    for check, value in checks.items():
        print(f"{check}: {value}")

    return checks


# ---------------------------------------------------------
# 6. FRAUD DISTRIBUTION
# ---------------------------------------------------------

def analyze_fraud_distribution(transactions):
    """Analyze the binary fraud target and scenario distribution."""

    class_counts = (
        transactions["is_fraud"]
        .value_counts()
        .sort_index()
        .rename_axis("is_fraud")
        .reset_index(name="transaction_count")
    )

    class_counts["percentage"] = (
        class_counts["transaction_count"]
        / len(transactions)
        * 100
    ).round(2)

    class_counts.to_csv(
        OUTPUT_DIR / "fraud_class_distribution.csv",
        index=False
    )

    scenario_counts = (
        transactions.loc[transactions["is_fraud"] == 1]
        ["fraud_scenario"]
        .value_counts()
        .rename_axis("fraud_scenario")
        .reset_index(name="transaction_count")
    )

    scenario_counts.to_csv(
        OUTPUT_DIR / "fraud_scenario_distribution.csv",
        index=False
    )

    print("\nFRAUD CLASS DISTRIBUTION")
    print(class_counts.to_string(index=False))

    print("\nFRAUD SCENARIO DISTRIBUTION")
    print(scenario_counts.to_string(index=False))

    return class_counts, scenario_counts


# ---------------------------------------------------------
# 7. DESCRIPTIVE STATISTICS
# ---------------------------------------------------------

def analyze_transaction_amounts(transactions):
    """Calculate overall and class-wise amount statistics."""

    overall = transactions["amount"].describe().to_frame(
        name="amount"
    )

    by_class = transactions.groupby("is_fraud")["amount"].agg(
        ["count", "mean", "median", "std", "min", "max"]
    )

    overall.to_csv(
        OUTPUT_DIR / "amount_descriptive_statistics.csv"
    )

    by_class.to_csv(
        OUTPUT_DIR / "amount_statistics_by_class.csv"
    )

    print("\nAMOUNT STATISTICS")
    print(overall)

    print("\nAMOUNT STATISTICS BY FRAUD CLASS")
    print(by_class)

    return overall, by_class


# ---------------------------------------------------------
# 8. TRANSACTION BEHAVIOUR
# ---------------------------------------------------------

def analyze_transaction_behaviour(transactions):
    """Analyze transaction type, channel, status and time."""

    type_distribution = (
        transactions["transaction_type"]
        .value_counts()
        .rename_axis("transaction_type")
        .reset_index(name="count")
    )

    channel_distribution = (
        transactions["payment_channel"]
        .value_counts()
        .rename_axis("payment_channel")
        .reset_index(name="count")
    )

    status_distribution = (
        transactions["transaction_status"]
        .value_counts()
        .rename_axis("transaction_status")
        .reset_index(name="count")
    )

    hourly_distribution = (
        transactions.assign(
            transaction_hour=transactions["timestamp"].dt.hour
        )
        .groupby("transaction_hour")
        .size()
        .reset_index(name="transaction_count")
    )

    type_distribution.to_csv(
        OUTPUT_DIR / "transaction_type_distribution.csv",
        index=False
    )

    channel_distribution.to_csv(
        OUTPUT_DIR / "payment_channel_distribution.csv",
        index=False
    )

    status_distribution.to_csv(
        OUTPUT_DIR / "transaction_status_distribution.csv",
        index=False
    )

    hourly_distribution.to_csv(
        OUTPUT_DIR / "hourly_transaction_distribution.csv",
        index=False
    )

    return (
        type_distribution,
        channel_distribution,
        status_distribution,
        hourly_distribution,
    )


# ---------------------------------------------------------
# 9. FRAUD BEHAVIOUR ANALYSIS
# ---------------------------------------------------------

def analyze_fraud_behaviour(transactions):
    """Compare transaction characteristics across fraud classes."""

    fraud_comparison = transactions.groupby("is_fraud").agg(
        transaction_count=("transaction_id", "count"),
        average_amount=("amount", "mean"),
        median_amount=("amount", "median"),
        unique_users=("sender_user_id", "nunique"),
    )

    fraud_comparison.to_csv(
        OUTPUT_DIR / "fraud_behaviour_comparison.csv"
    )

    hourly_fraud = (
        transactions.assign(
            transaction_hour=transactions["timestamp"].dt.hour
        )
        .groupby(["transaction_hour", "is_fraud"])
        .size()
        .reset_index(name="transaction_count")
    )

    hourly_fraud.to_csv(
        OUTPUT_DIR / "hourly_fraud_comparison.csv",
        index=False
    )

    type_fraud = (
        transactions.groupby(
            ["transaction_type", "is_fraud"]
        )
        .size()
        .reset_index(name="transaction_count")
    )

    type_fraud.to_csv(
        OUTPUT_DIR / "fraud_by_transaction_type.csv",
        index=False
    )

    channel_fraud = (
        transactions.groupby(
            ["payment_channel", "is_fraud"]
        )
        .size()
        .reset_index(name="transaction_count")
    )

    channel_fraud.to_csv(
        OUTPUT_DIR / "fraud_by_payment_channel.csv",
        index=False
    )

    print("\nFRAUD BEHAVIOUR COMPARISON")
    print(fraud_comparison)

    return fraud_comparison


# ---------------------------------------------------------
# 10. VISUALIZATIONS
# ---------------------------------------------------------

def create_visualizations(transactions, class_counts, scenario_counts):
    """Create interactive Plotly charts and save them as HTML."""

    # Chart 1: Fraud class distribution
    fig = px.bar(
        class_counts,
        x="is_fraud",
        y="transaction_count",
        color="is_fraud",
        text="percentage",
        title="Transaction Class Distribution",
        labels={
            "is_fraud": "Fraud Label",
            "transaction_count": "Number of Transactions",
            "percentage": "Percentage",
        },
    )

    fig.write_html(OUTPUT_DIR / "01_fraud_class_distribution.html")

    # Chart 2: Fraud scenario distribution
    fig = px.bar(
        scenario_counts,
        x="fraud_scenario",
        y="transaction_count",
        text="transaction_count",
        title="Fraud Transactions by Scenario",
        labels={
            "fraud_scenario": "Fraud Scenario",
            "transaction_count": "Number of Transactions",
        },
    )

    fig.write_html(OUTPUT_DIR / "02_fraud_scenario_distribution.html")

    # Chart 3: Transaction amount distribution
    fig = px.histogram(
        transactions,
        x="amount",
        color="is_fraud",
        nbins=60,
        marginal="box",
        title="Transaction Amount Distribution: Fraud vs Legitimate",
        labels={
            "amount": "Transaction Amount",
            "is_fraud": "Fraud Label",
        },
        opacity=0.7,
    )

    fig.write_html(OUTPUT_DIR / "03_transaction_amount_distribution.html")

    # Chart 4: Transaction activity by hour
    hourly = transactions.assign(
        transaction_hour=transactions["timestamp"].dt.hour
    )

    hourly = (
        hourly.groupby(["transaction_hour", "is_fraud"])
        .size()
        .reset_index(name="transaction_count")
    )

    fig = px.line(
        hourly,
        x="transaction_hour",
        y="transaction_count",
        color="is_fraud",
        markers=True,
        title="Transaction Activity by Hour",
        labels={
            "transaction_hour": "Hour of Day",
            "transaction_count": "Number of Transactions",
            "is_fraud": "Fraud Label",
        },
    )

    fig.write_html(OUTPUT_DIR / "04_hourly_transaction_activity.html")

    # Chart 5: Transaction types by fraud class
    type_data = (
        transactions.groupby(
            ["transaction_type", "is_fraud"]
        )
        .size()
        .reset_index(name="transaction_count")
    )

    fig = px.bar(
        type_data,
        x="transaction_type",
        y="transaction_count",
        color="is_fraud",
        barmode="group",
        title="Transaction Types by Fraud Class",
    )

    fig.write_html(OUTPUT_DIR / "05_transaction_type_by_fraud.html")

    # Chart 6: Fraud rate by payment channel
    channel_data = (
        transactions.groupby("payment_channel")
        .agg(
            total_transactions=("transaction_id", "count"),
            fraud_transactions=("is_fraud", "sum"),
        )
        .reset_index()
    )

    channel_data["fraud_rate_percentage"] = (
        channel_data["fraud_transactions"]
        / channel_data["total_transactions"]
        * 100
    )

    fig = px.bar(
        channel_data,
        x="payment_channel",
        y="fraud_rate_percentage",
        text="fraud_rate_percentage",
        title="Fraud Rate by Payment Channel",
        labels={
            "payment_channel": "Payment Channel",
            "fraud_rate_percentage": "Fraud Rate (%)",
        },
    )

    fig.write_html(OUTPUT_DIR / "06_fraud_rate_by_channel.html")

    print("\nInteractive visualizations exported successfully.")


# ---------------------------------------------------------
# 11. MAIN EXECUTION
# ---------------------------------------------------------

def main():
    print("=" * 60)
    print("UPI FRAUD INTELLIGENCE PLATFORM")
    print("PHASE 03: INITIAL EDA AND DATA QUALITY ASSESSMENT")
    print("=" * 60)

    datasets = load_datasets()

    transactions = datasets["transactions"]

    profile_datasets(datasets)

    analyze_missing_values(datasets)

    analyze_transaction_nulls_by_type(transactions)

    transaction_quality_checks(transactions)

    class_counts, scenario_counts = analyze_fraud_distribution(
        transactions
    )

    analyze_transaction_amounts(transactions)

    analyze_transaction_behaviour(transactions)

    analyze_fraud_behaviour(transactions)

    create_visualizations(
        transactions,
        class_counts,
        scenario_counts,
    )

    print("\n" + "=" * 60)
    print("INITIAL PHASE 03 ANALYSIS COMPLETED")
    print(f"Reports saved to: {OUTPUT_DIR}")
    print("=" * 60)


if __name__ == "__main__":
    main()
