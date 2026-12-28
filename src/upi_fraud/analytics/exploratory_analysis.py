
"""UPI Fraud Intelligence Platform
Phase 03: Initial EDA and Data Quality Assessment
"""

from pathlib import Path

import numpy as np
import pandas as pd
import plotly.express as px


# =========================================================
# 1. PROJECT CONFIGURATION
# =========================================================

PROJECT_ROOT = Path(__file__).resolve().parents[3]

DATA_DIR = PROJECT_ROOT / "data" / "raw" / "generated"
OUTPUT_DIR = PROJECT_ROOT / "reports" / "phase_03"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

FRAUD_LABELS = [0, 1]


# =========================================================
# 2. UTILITY FUNCTIONS
# =========================================================

def save_report(dataframe, filename):
    """Save an analytical report as CSV."""

    dataframe.to_csv(
        OUTPUT_DIR / filename,
        index=False
    )


def validate_columns(df, required_columns, dataset_name):
    """Ensure required columns exist."""

    missing = set(required_columns) - set(df.columns)

    if missing:
        raise ValueError(
            f"{dataset_name} is missing required columns: {missing}"
        )


def calculate_fraud_rate(group):
    """Calculate fraud rate using valid binary fraud labels."""

    valid = group["is_fraud"].isin(FRAUD_LABELS)

    if valid.sum() == 0:
        return np.nan

    return group.loc[valid, "is_fraud"].mean() * 100


# =========================================================
# 3. LOAD DATASETS
# =========================================================

def load_datasets():
    """Load all generated datasets required for Phase 03."""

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

    for name, filename in required_files.items():

        file_path = DATA_DIR / filename

        if not file_path.exists():
            raise FileNotFoundError(
                f"Required dataset not found: {file_path}"
            )

        datasets[name] = pd.read_csv(file_path)

    for name in ["transactions", "transactions_base"]:

        validate_columns(
            datasets[name],
            ["timestamp"],
            name
        )

        datasets[name]["timestamp"] = pd.to_datetime(
            datasets[name]["timestamp"],
            errors="coerce"
        )

    validate_columns(
        datasets["transactions"],
        [
            "transaction_id",
            "sender_user_id",
            "amount",
            "timestamp",
            "transaction_type",
            "payment_channel",
            "transaction_status",
            "is_fraud",
            "fraud_scenario",
        ],
        "transactions"
    )

    print("\nAll required datasets loaded successfully.")

    return datasets


# =========================================================
# 4. DATASET PROFILING
# =========================================================

def profile_datasets(datasets):
    """Generate structural profiles for all datasets."""

    reports = []

    for name, df in datasets.items():

        reports.append({

            "dataset": name,

            "rows": len(df),

            "columns": len(df.columns),

            "duplicate_rows": int(
                df.duplicated().sum()
            ),

            "missing_cells": int(
                df.isna().sum().sum()
            ),

            "memory_usage_mb": round(
                df.memory_usage(deep=True).sum()
                / (1024 ** 2),
                3
            ),

        })

    profile_df = pd.DataFrame(reports)

    save_report(
        profile_df,
        "dataset_profile.csv"
    )

    print("\nDATASET PROFILE")
    print(profile_df.to_string(index=False))

    return profile_df


# =========================================================
# 5. MISSING VALUE ANALYSIS
# =========================================================

def analyze_missing_values(datasets):
    """Analyze missing values across all datasets."""

    reports = []

    for name, df in datasets.items():

        for column in df.columns:

            missing_count = int(
                df[column].isna().sum()
            )

            reports.append({

                "dataset": name,

                "column": column,

                "missing_count": missing_count,

                "missing_percentage": round(
                    missing_count / len(df) * 100,
                    3
                ) if len(df) else 0,

            })

    missing_df = pd.DataFrame(reports)

    save_report(
        missing_df,
        "missing_value_report.csv"
    )

    print("\nMISSING VALUE REPORT")

    nonzero = missing_df[
        missing_df["missing_count"] > 0
    ]

    if nonzero.empty:
        print("No missing values found.")

    else:
        print(nonzero.to_string(index=False))

    return missing_df


def analyze_transaction_nulls_by_type(transactions):
    """
    Investigate conditional missing values in P2P and P2M.

    Missing fields are not automatically considered errors.
    Their validity depends on transaction type.
    """

    columns = [
        "receiver_account_id",
        "beneficiary_id",
        "merchant_id",
    ]

    validate_columns(
        transactions,
        ["transaction_type"] + columns,
        "transactions"
    )

    reports = []

    for transaction_type, group in transactions.groupby(
        "transaction_type",
        dropna=False
    ):

        for column in columns:

            missing_count = int(
                group[column].isna().sum()
            )

            reports.append({

                "transaction_type": transaction_type,

                "column": column,

                "missing_count": missing_count,

                "total_records": len(group),

                "missing_percentage": round(
                    group[column].isna().mean() * 100,
                    2
                ) if len(group) else 0,

            })

    result = pd.DataFrame(reports)

    save_report(
        result,
        "conditional_transaction_nulls.csv"
    )

    print("\nCONDITIONAL TRANSACTION NULL ANALYSIS")
    print(result.to_string(index=False))

    return result


# =========================================================
# 6. TRANSACTION DATA QUALITY
# =========================================================

def transaction_quality_checks(transactions):
    """Perform initial transaction-level quality checks."""

    validate_columns(
        transactions,
        [
            "transaction_id",
            "is_fraud",
            "amount",
            "timestamp",
            "fraud_scenario",
        ],
        "transactions"
    )

    fraud_valid = transactions["is_fraud"].isin(
        FRAUD_LABELS
    )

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
            (~fraud_valid).sum()
        ),

        "negative_amounts": int(
            (transactions["amount"] < 0).sum()
        ),

        "zero_amounts": int(
            (transactions["amount"] == 0).sum()
        ),

        "non_numeric_amounts": int(
            transactions["amount"].isna().sum()
        ),

        "non_finite_amounts": int(
            (~np.isfinite(
                pd.to_numeric(
                    transactions["amount"],
                    errors="coerce"
                )
            )).sum()
        ),

        "invalid_timestamps": int(
            transactions["timestamp"].isna().sum()
        ),

        "missing_fraud_scenarios_for_fraud": int(
            (
                (transactions["is_fraud"] == 1)
                & transactions["fraud_scenario"].isna()
            ).sum()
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

    save_report(
        quality_df,
        "transaction_quality_checks.csv"
    )

    print("\nTRANSACTION QUALITY CHECKS")

    print(quality_df.to_string(index=False))

    return checks


# =========================================================
# 7. FRAUD CLASS DISTRIBUTION
# =========================================================

def analyze_fraud_distribution(transactions):
    """Analyze fraud class and fraud scenario distributions."""

    valid_transactions = transactions[
        transactions["is_fraud"].isin(FRAUD_LABELS)
    ]

    class_counts = (
        valid_transactions["is_fraud"]
        .value_counts()
        .sort_index()
        .rename_axis("is_fraud")
        .reset_index(name="transaction_count")
    )

    class_counts["percentage"] = (
        class_counts["transaction_count"]
        / len(valid_transactions)
        * 100
    ).round(2)

    save_report(
        class_counts,
        "fraud_class_distribution.csv"
    )

    fraud_records = valid_transactions[
        valid_transactions["is_fraud"] == 1
    ]

    scenario_counts = (
        fraud_records["fraud_scenario"]
        .value_counts(dropna=False)
        .rename_axis("fraud_scenario")
        .reset_index(name="transaction_count")
    )

    save_report(
        scenario_counts,
        "fraud_scenario_distribution.csv"
    )

    print("\nFRAUD CLASS DISTRIBUTION")
    print(class_counts.to_string(index=False))

    print("\nFRAUD SCENARIO DISTRIBUTION")
    print(scenario_counts.to_string(index=False))

    return class_counts, scenario_counts


# =========================================================
# 8. TRANSACTION AMOUNT STATISTICS
# =========================================================

def analyze_transaction_amounts(transactions):
    """Analyze amount distributions and potential outliers."""

    valid = transactions[
        np.isfinite(
            pd.to_numeric(
                transactions["amount"],
                errors="coerce"
            )
        )
    ].copy()

    valid["amount"] = pd.to_numeric(
        valid["amount"],
        errors="coerce"
    )

    # Overall descriptive statistics

    overall = valid["amount"].describe().to_frame(
        name="amount"
    )

    overall["skewness"] = valid["amount"].skew()

    overall["kurtosis"] = valid["amount"].kurt()

    save_report(
        overall.reset_index(names="statistic"),
        "amount_descriptive_statistics.csv"
    )

    # Class-wise descriptive statistics

    by_class = valid.groupby("is_fraud")["amount"].agg(
        [
            "count",
            "mean",
            "median",
            "std",
            "min",
            "max",
            "skew",
            "var",
        ]
    )

    by_class["q25"] = valid.groupby(
        "is_fraud"
    )["amount"].quantile(0.25)

    by_class["q75"] = valid.groupby(
        "is_fraud"
    )["amount"].quantile(0.75)

    by_class["iqr"] = (
        by_class["q75"] - by_class["q25"]
    )

    save_report(
        by_class.reset_index(),
        "amount_statistics_by_class.csv"
    )

    # IQR outlier analysis

    q1 = valid["amount"].quantile(0.25)

    q3 = valid["amount"].quantile(0.75)

    iqr = q3 - q1

    lower_bound = q1 - 1.5 * iqr

    upper_bound = q3 + 1.5 * iqr

    valid["is_iqr_outlier"] = (
        (valid["amount"] < lower_bound)
        | (valid["amount"] > upper_bound)
    )

    outlier_summary = (
        valid.groupby("is_fraud")
        .agg(
            total_transactions=("amount", "count"),
            outlier_transactions=("is_iqr_outlier", "sum"),
        )
        .reset_index()
    )

    outlier_summary["outlier_percentage"] = (
        outlier_summary["outlier_transactions"]
        / outlier_summary["total_transactions"]
        * 100
    ).round(2)

    save_report(
        outlier_summary,
        "amount_outlier_analysis.csv"
    )

    print("\nOVERALL AMOUNT STATISTICS")
    print(overall)

    print("\nAMOUNT STATISTICS BY FRAUD CLASS")
    print(by_class)

    print("\nIQR OUTLIER SUMMARY")
    print(outlier_summary.to_string(index=False))

    return overall, by_class, outlier_summary


# =========================================================
# 9. TRANSACTION BEHAVIOUR ANALYSIS
# =========================================================

def analyze_transaction_behaviour(transactions):
    """Analyze transaction type, channel, status and time."""

    distributions = {}

    columns = [
        "transaction_type",
        "payment_channel",
        "transaction_status",
    ]

    for column in columns:

        distribution = (
            transactions[column]
            .value_counts(dropna=False)
            .rename_axis(column)
            .reset_index(name="count")
        )

        distributions[column] = distribution

        save_report(
            distribution,
            f"{column}_distribution.csv"
        )

    # Hourly transaction activity

    hourly = transactions.assign(
        transaction_hour=transactions["timestamp"].dt.hour
    )

    hourly_distribution = (
        hourly.groupby("transaction_hour")
        .size()
        .reset_index(name="transaction_count")
    )

    save_report(
        hourly_distribution,
        "hourly_transaction_distribution.csv"
    )

    return distributions, hourly_distribution


# =========================================================
# 10. FRAUD BEHAVIOUR ANALYSIS
# =========================================================

def analyze_fraud_behaviour(transactions):
    """Analyze fraud patterns across transaction characteristics."""

    valid = transactions[
        transactions["is_fraud"].isin(FRAUD_LABELS)
    ].copy()

    # Overall fraud comparison

    fraud_comparison = valid.groupby("is_fraud").agg(

        transaction_count=("transaction_id", "count"),

        average_amount=("amount", "mean"),

        median_amount=("amount", "median"),

        unique_users=("sender_user_id", "nunique"),

    )

    save_report(
        fraud_comparison.reset_index(),
        "fraud_behaviour_comparison.csv"
    )

    # Fraud rates across categorical variables

    categorical_columns = [
        "transaction_type",
        "payment_channel",
        "transaction_status",
    ]

    fraud_rate_reports = {}

    for column in categorical_columns:

        result = (
            valid.groupby(column, dropna=False)
            .agg(
                total_transactions=("transaction_id", "count"),
                fraud_transactions=("is_fraud", "sum"),
            )
            .reset_index()
        )

        result["fraud_rate_percentage"] = (
            result["fraud_transactions"]
            / result["total_transactions"]
            * 100
        ).round(2)

        fraud_rate_reports[column] = result

        save_report(
            result,
            f"fraud_rate_by_{column}.csv"
        )

    # Hourly fraud rate and volume

    valid["transaction_hour"] = (
        valid["timestamp"].dt.hour
    )

    hourly_fraud = (
        valid.groupby("transaction_hour")
        .agg(
            total_transactions=("transaction_id", "count"),
            fraud_transactions=("is_fraud", "sum"),
        )
        .reset_index()
    )

    hourly_fraud["fraud_rate_percentage"] = (
        hourly_fraud["fraud_transactions"]
        / hourly_fraud["total_transactions"]
        * 100
    ).round(2)

    save_report(
        hourly_fraud,
        "hourly_fraud_analysis.csv"
    )

    # Fraud by transaction type and class

    type_fraud = (
        valid.groupby(
            ["transaction_type", "is_fraud"],
            dropna=False
        )
        .size()
        .reset_index(name="transaction_count")
    )

    save_report(
        type_fraud,
        "fraud_by_transaction_type.csv"
    )

    # Fraud by payment channel and class

    channel_fraud = (
        valid.groupby(
            ["payment_channel", "is_fraud"],
            dropna=False
        )
        .size()
        .reset_index(name="transaction_count")
    )

    save_report(
        channel_fraud,
        "fraud_by_payment_channel.csv"
    )

    print("\nFRAUD BEHAVIOUR COMPARISON")
    print(fraud_comparison)

    print("\nFRAUD RATES BY CATEGORY")

    for column, result in fraud_rate_reports.items():

        print(f"\n{column.upper()}")

        print(result.to_string(index=False))

    print("\nHOURLY FRAUD ANALYSIS")
    print(hourly_fraud.to_string(index=False))

    return (
        fraud_comparison,
        fraud_rate_reports,
        hourly_fraud,
    )


# =========================================================
# 11. USER-LEVEL BEHAVIOUR
# =========================================================

def analyze_user_behaviour(transactions):
    """Analyze transaction frequency and fraud activity per user."""

    valid = transactions[
        transactions["is_fraud"].isin(FRAUD_LABELS)
    ].copy()

    user_activity = (
        valid.groupby("sender_user_id")
        .agg(
            total_transactions=("transaction_id", "count"),
            total_amount=("amount", "sum"),
            average_amount=("amount", "mean"),
            fraud_transactions=("is_fraud", "sum"),
        )
        .reset_index()
    )

    user_activity["fraud_rate_percentage"] = (
        user_activity["fraud_transactions"]
        / user_activity["total_transactions"]
        * 100
    ).round(2)

    save_report(
        user_activity,
        "user_transaction_behaviour.csv"
    )

    print("\nUSER-LEVEL BEHAVIOUR SUMMARY")

    print(
        user_activity.describe(
            include="all"
        ).to_string()
    )

    return user_activity


# =========================================================
# 12. CORRELATION ANALYSIS
# =========================================================

def analyze_correlations(transactions):
    """Calculate correlations between numerical variables."""

    numeric = transactions.select_dtypes(
        include=np.number
    )

    if numeric.empty:
        print("\nNo numerical columns available for correlation.")

        return pd.DataFrame()

    correlation = numeric.corr(
        method="pearson"
    )

    save_report(
        correlation.reset_index(names="feature"),
        "numerical_correlation_matrix.csv"
    )

    print("\nNUMERICAL CORRELATION MATRIX")

    print(correlation.round(3))

    return correlation


# =========================================================
# 13. VISUALIZATIONS
# =========================================================

def create_visualizations(
    transactions,
    class_counts,
    scenario_counts,
    outlier_summary,
    fraud_rate_reports,
    hourly_fraud,
):
    """Generate interactive Plotly visualizations."""

    valid = transactions[
        transactions["is_fraud"].isin(FRAUD_LABELS)
    ].copy()

    # -----------------------------------------------------
    # Chart 01: Fraud class distribution
    # -----------------------------------------------------

    fig = px.bar(
        class_counts,
        x="is_fraud",
        y="transaction_count",
        color="is_fraud",
        text="percentage",
        title="Transaction Class Distribution",
        labels={
            "is_fraud": "Fraud Label",
            "transaction_count": "Transactions",
            "percentage": "Percentage (%)",
        },
    )

    fig.update_layout(
        xaxis=dict(type="category")
    )

    fig.write_html(
        OUTPUT_DIR / "01_fraud_class_distribution.html"
    )

    # -----------------------------------------------------
    # Chart 02: Fraud scenario distribution
    # -----------------------------------------------------

    if not scenario_counts.empty:

        fig = px.bar(
            scenario_counts,
            x="fraud_scenario",
            y="transaction_count",
            text="transaction_count",
            title="Fraud Transactions by Scenario",
        )

        fig.write_html(
            OUTPUT_DIR / "02_fraud_scenario_distribution.html"
        )

    # -----------------------------------------------------
    # Chart 03: Transaction amount distribution
    # -----------------------------------------------------

    fig = px.histogram(
        valid,
        x="amount",
        color="is_fraud",
        nbins=60,
        marginal="box",
        barmode="overlay",
        opacity=0.65,
        title="Transaction Amount Distribution: Fraud vs Legitimate",
    )

    fig.write_html(
        OUTPUT_DIR / "03_transaction_amount_distribution.html"
    )

    # -----------------------------------------------------
    # Chart 04: Hourly transaction activity
    # -----------------------------------------------------

    hourly = (
        valid.assign(
            transaction_hour=valid["timestamp"].dt.hour
        )
        .groupby(
            ["transaction_hour", "is_fraud"]
        )
        .size()
        .reset_index(name="transaction_count")
    )

    fig = px.line(
        hourly,
        x="transaction_hour",
        y="transaction_count",
        color="is_fraud",
        markers=True,
        title="Hourly Transaction Activity by Fraud Class",
    )

    fig.write_html(
        OUTPUT_DIR / "04_hourly_transaction_activity.html"
    )

    # -----------------------------------------------------
    # Chart 05: Transaction type by fraud class
    # -----------------------------------------------------

    type_data = (
        valid.groupby(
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

    fig.write_html(
        OUTPUT_DIR / "05_transaction_type_by_fraud.html"
    )

    # -----------------------------------------------------
    # Chart 06: Fraud rate by payment channel
    # -----------------------------------------------------

    channel_data = fraud_rate_reports[
        "payment_channel"
    ]

    fig = px.bar(
        channel_data,
        x="payment_channel",
        y="fraud_rate_percentage",
        text="fraud_rate_percentage",
        title="Fraud Rate by Payment Channel",
        labels={
            "fraud_rate_percentage": "Fraud Rate (%)"
        },
    )

    fig.write_html(
        OUTPUT_DIR / "06_fraud_rate_by_channel.html"
    )

    # -----------------------------------------------------
    # Chart 07: Fraud rate by transaction type
    # -----------------------------------------------------

    type_rate = fraud_rate_reports[
        "transaction_type"
    ]

    fig = px.bar(
        type_rate,
        x="transaction_type",
        y="fraud_rate_percentage",
        text="fraud_rate_percentage",
        title="Fraud Rate by Transaction Type",
    )

    fig.write_html(
        OUTPUT_DIR / "07_fraud_rate_by_transaction_type.html"
    )

    # -----------------------------------------------------
    # Chart 08: Fraud rate by transaction hour
    # -----------------------------------------------------

    fig = px.line(
        hourly_fraud,
        x="transaction_hour",
        y="fraud_rate_percentage",
        markers=True,
        title="Hourly Fraud Rate",
        labels={
            "transaction_hour": "Hour of Day",
            "fraud_rate_percentage": "Fraud Rate (%)",
        },
    )

    fig.write_html(
        OUTPUT_DIR / "08_hourly_fraud_rate.html"
    )

    # -----------------------------------------------------
    # Chart 09: Amount outlier comparison
    # -----------------------------------------------------

    fig = px.bar(
        outlier_summary,
        x="is_fraud",
        y="outlier_percentage",
        color="is_fraud",
        text="outlier_percentage",
        title="Amount Outlier Percentage by Fraud Class",
    )

    fig.update_layout(
        xaxis=dict(type="category")
    )

    fig.write_html(
        OUTPUT_DIR / "09_amount_outlier_comparison.html"
    )

    # -----------------------------------------------------
    # Chart 10: Fraud rate by transaction status
    # -----------------------------------------------------

    status_rate = fraud_rate_reports[
        "transaction_status"
    ]

    fig = px.bar(
        status_rate,
        x="transaction_status",
        y="fraud_rate_percentage",
        text="fraud_rate_percentage",
        title="Fraud Rate by Transaction Status",
    )

    fig.write_html(
        OUTPUT_DIR / "10_fraud_rate_by_status.html"
    )

    print("\nAll interactive visualizations exported successfully.")


# =========================================================
# 14. MAIN EXECUTION
# =========================================================

def main():

    print("=" * 65)

    print("UPI FRAUD INTELLIGENCE PLATFORM")

    print("PHASE 03: INITIAL EDA AND DATA QUALITY ASSESSMENT")

    print("=" * 65)

    # Load datasets

    datasets = load_datasets()

    transactions = datasets["transactions"]

    # Dataset profiling

    profile_datasets(datasets)

    # Missing-value analysis

    analyze_missing_values(datasets)

    analyze_transaction_nulls_by_type(
        transactions
    )

    # Transaction quality

    transaction_quality_checks(
        transactions
    )

    # Fraud distribution

    class_counts, scenario_counts = (
        analyze_fraud_distribution(
            transactions
        )
    )

    # Amount statistics

    overall, by_class, outlier_summary = (
        analyze_transaction_amounts(
            transactions
        )
    )

    # Transaction behaviour

    analyze_transaction_behaviour(
        transactions
    )

    # Fraud behaviour

    (
        fraud_comparison,
        fraud_rate_reports,
        hourly_fraud,
    ) = analyze_fraud_behaviour(
        transactions
    )

    # User behaviour

    analyze_user_behaviour(
        transactions
    )

    # Correlation analysis

    analyze_correlations(
        transactions
    )

    # Visualizations

    create_visualizations(
        transactions,
        class_counts,
        scenario_counts,
        outlier_summary,
        fraud_rate_reports,
        hourly_fraud,
    )

    print("\n" + "=" * 65)

    print("PHASE 03 ANALYSIS COMPLETED SUCCESSFULLY")

    print(f"Reports saved to: {OUTPUT_DIR}")

    print("=" * 65)


if __name__ == "__main__":

    main()
