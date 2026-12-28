
"""
UPI Fraud Intelligence Platform
Phase 03: Initial EDA and Data Quality Assessment

Purpose:
1. Profile generated datasets.
2. Investigate missing values.
3. Validate transaction data quality.
4. Analyze fraud class and scenario distributions.
5. Analyze transaction amount distributions.
6. Investigate transaction and fraud behaviour.
7. Analyze user-level activity.
8. Investigate numerical relationships.
9. Generate interactive Plotly visualizations.

Output:
reports/phase_03/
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

TRANSACTION_TYPES = ["P2P", "P2M"]

EXPECTED_HOURS = list(range(24))

WILSON_Z_95 = 1.959963984540054

# Columns that represent identifiers rather than
# meaningful continuous numerical measurements.
IDENTIFIER_COLUMNS = [
    "transaction_id",
    "sender_user_id",
    "sender_account_id",
    "receiver_account_id",
    "beneficiary_id",
    "device_id",
    "merchant_id",
]


# =========================================================
# 2. UTILITY FUNCTIONS
# =========================================================

def save_report(dataframe, filename):
    """Save an analytical report as CSV."""

    output_path = OUTPUT_DIR / filename

    dataframe.to_csv(
        output_path,
        index=False
    )


def validate_columns(df, required_columns, dataset_name):
    """Ensure all required columns exist."""

    missing = set(required_columns) - set(df.columns)

    if missing:
        raise ValueError(
            f"{dataset_name} is missing required columns: "
            f"{sorted(missing)}"
        )


def calculate_fraud_rate(group):
    """Calculate fraud rate using valid binary fraud labels."""

    valid = group["is_fraud"].isin(FRAUD_LABELS)

    if valid.sum() == 0:
        return np.nan

    return group.loc[valid, "is_fraud"].mean() * 100


def add_fraud_rate_confidence_intervals(
    report,
    successes_column="fraud_transactions",
    total_column="total_transactions",
):
    """Add two-sided 95% Wilson intervals for binomial fraud rates."""

    result = report.copy()
    successes = result[successes_column].astype(float)
    totals = result[total_column].astype(float)
    z = WILSON_Z_95

    rate = successes.div(totals.replace(0, np.nan))
    denominator = 1 + (z ** 2 / totals.replace(0, np.nan))
    center = (rate + z ** 2 / (2 * totals.replace(0, np.nan))) / denominator
    margin = (
        z
        * np.sqrt(
            rate * (1 - rate) / totals.replace(0, np.nan)
            + z ** 2 / (4 * totals.replace(0, np.nan) ** 2)
        )
        / denominator
    )

    result["fraud_rate_ci_lower_percentage"] = (
        ((center - margin).clip(lower=0) * 100).round(2)
    )
    result["fraud_rate_ci_upper_percentage"] = (
        ((center + margin).clip(upper=1) * 100).round(2)
    )
    return result


def add_fraud_rate_error_bars(figure, data):
    """Show the reported Wilson interval as asymmetric Plotly error bars."""

    rate = data["fraud_rate_percentage"]
    figure.update_traces(
        error_y={
            "type": "data",
            "array": (
                data["fraud_rate_ci_upper_percentage"] - rate
            ).clip(lower=0).tolist(),
            "arrayminus": (
                rate - data["fraud_rate_ci_lower_percentage"]
            ).clip(lower=0).tolist(),
            "visible": True,
            "thickness": 1.2,
            "width": 4,
        }
    )
    return figure


def prepare_valid_transactions(transactions):
    """
    Return transactions with valid fraud labels and
    finite numeric transaction amounts.
    """

    validate_columns(
        transactions,
        ["is_fraud", "amount"],
        "transactions"
    )

    numeric_amount = pd.to_numeric(
        transactions["amount"],
        errors="coerce"
    )

    valid_amount = (
        numeric_amount.notna()
        & np.isfinite(numeric_amount)
    )

    valid_label = transactions["is_fraud"].isin(
        FRAUD_LABELS
    )

    valid = transactions[
        valid_amount & valid_label
    ].copy()

    valid["amount"] = numeric_amount.loc[
        valid.index
    ]

    return valid


def prepare_hourly_data(transactions):
    """Prepare hourly data with all 24 hours represented."""

    hourly = transactions.copy()

    hourly["transaction_hour"] = (
        hourly["timestamp"].dt.hour
    )

    hourly = hourly.dropna(
        subset=["transaction_hour"]
    )

    return hourly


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

    # Parse transaction timestamps.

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

    print(
        profile_df.to_string(index=False)
    )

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

        print(
            nonzero.to_string(index=False)
        )

    return missing_df


def analyze_transaction_nulls_by_type(transactions):
    """
    Investigate conditional missing values in P2P and P2M.

    Missing relationship fields are not automatically errors.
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

    print(
        result.to_string(index=False)
    )

    return result


# =========================================================
# 6. TRANSACTION DATA QUALITY
# =========================================================

def transaction_quality_checks(transactions):
    """Perform transaction-level data quality checks."""

    validate_columns(
        transactions,
        [
            "transaction_id",
            "is_fraud",
            "amount",
            "timestamp",
            "fraud_scenario",
            "transaction_type",
            "receiver_account_id",
            "beneficiary_id",
            "merchant_id",
        ],
        "transactions"
    )

    # -----------------------------------------------------
    # Fraud label validation
    # -----------------------------------------------------

    missing_labels = transactions[
        "is_fraud"
    ].isna()

    valid_labels = transactions[
        "is_fraud"
    ].isin(FRAUD_LABELS)

    invalid_labels = (
        ~missing_labels
        & ~valid_labels
    )

    # -----------------------------------------------------
    # Amount validation
    # -----------------------------------------------------

    numeric_amount = pd.to_numeric(
        transactions["amount"],
        errors="coerce"
    )

    missing_amounts = transactions[
        "amount"
    ].isna()

    non_numeric_amounts = (
        numeric_amount.isna()
        & ~missing_amounts
    )

    finite_amounts = (
        numeric_amount.notna()
        & np.isfinite(numeric_amount)
    )

    non_finite_amounts = (
        numeric_amount.notna()
        & ~np.isfinite(numeric_amount)
    )

    negative_amounts = (
        finite_amounts
        & (numeric_amount < 0)
    )

    zero_amounts = (
        finite_amounts
        & (numeric_amount == 0)
    )

    # -----------------------------------------------------
    # Transaction ID validation
    # -----------------------------------------------------

    transaction_ids = transactions[
        "transaction_id"
    ]

    duplicate_transaction_ids = (
        transaction_ids.dropna().duplicated().sum()
    )

    # -----------------------------------------------------
    # Fraud scenario validation
    # -----------------------------------------------------

    fraud_records = transactions[
        "is_fraud"
    ].eq(1)

    legitimate_records = transactions[
        "is_fraud"
    ].eq(0)

    missing_fraud_scenarios = (
        fraud_records
        & transactions["fraud_scenario"].isna()
    )

    scenarios_on_legitimate_records = (
        legitimate_records
        & transactions["fraud_scenario"].notna()
    )

    # -----------------------------------------------------
    # Compile quality checks
    # -----------------------------------------------------

    checks = {

        "total_transactions": len(transactions),

        "duplicate_transaction_ids": int(
            duplicate_transaction_ids
        ),

        "missing_transaction_ids": int(
            transaction_ids.isna().sum()
        ),

        "missing_fraud_labels": int(
            missing_labels.sum()
        ),

        "invalid_fraud_labels": int(
            invalid_labels.sum()
        ),

        "missing_amounts": int(
            missing_amounts.sum()
        ),

        "non_numeric_amounts": int(
            non_numeric_amounts.sum()
        ),

        "negative_amounts": int(
            negative_amounts.sum()
        ),

        "zero_amounts": int(
            zero_amounts.sum()
        ),

        "non_finite_amounts": int(
            non_finite_amounts.sum()
        ),

        "invalid_timestamps": int(
            transactions["timestamp"].isna().sum()
        ),

        "invalid_transaction_types": int(
            (~transactions["transaction_type"].isin(
                TRANSACTION_TYPES
            )).sum()
        ),

        "p2p_missing_receiver_accounts": int(
            (
                transactions["transaction_type"].eq("P2P")
                & transactions["receiver_account_id"].isna()
            ).sum()
        ),

        "p2p_with_merchant_ids": int(
            (
                transactions["transaction_type"].eq("P2P")
                & transactions["merchant_id"].notna()
            ).sum()
        ),

        "p2m_missing_merchant_ids": int(
            (
                transactions["transaction_type"].eq("P2M")
                & transactions["merchant_id"].isna()
            ).sum()
        ),

        "p2m_with_receiver_accounts": int(
            (
                transactions["transaction_type"].eq("P2M")
                & transactions["receiver_account_id"].notna()
            ).sum()
        ),

        "p2m_with_beneficiary_ids": int(
            (
                transactions["transaction_type"].eq("P2M")
                & transactions["beneficiary_id"].notna()
            ).sum()
        ),

        "missing_fraud_scenarios_for_fraud": int(
            missing_fraud_scenarios.sum()
        ),

        "fraud_scenarios_on_legitimate_records": int(
            scenarios_on_legitimate_records.sum()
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

    print(
        quality_df.to_string(index=False)
    )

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
        .reindex(FRAUD_LABELS, fill_value=0)
        .rename_axis("is_fraud")
        .reset_index(name="transaction_count")
    )

    total = class_counts[
        "transaction_count"
    ].sum()

    class_counts["percentage"] = (
        class_counts["transaction_count"]
        / total * 100
        if total > 0
        else 0
    )

    class_counts["percentage"] = (
        class_counts["percentage"].round(2)
    )

    class_counts["class_name"] = (
        class_counts["is_fraud"]
        .map({
            0: "Legitimate",
            1: "Fraud",
        })
    )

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

    scenario_total = scenario_counts[
        "transaction_count"
    ].sum()

    scenario_counts["percentage"] = (
        scenario_counts["transaction_count"]
        / scenario_total * 100
        if scenario_total > 0
        else 0
    )

    scenario_counts["percentage"] = (
        scenario_counts["percentage"].round(2)
    )

    save_report(
        scenario_counts,
        "fraud_scenario_distribution.csv"
    )

    print("\nFRAUD CLASS DISTRIBUTION")

    print(
        class_counts.to_string(index=False)
    )

    print("\nFRAUD SCENARIO DISTRIBUTION")

    print(
        scenario_counts.to_string(index=False)
    )

    return class_counts, scenario_counts


# =========================================================
# 8. TRANSACTION AMOUNT STATISTICS
# =========================================================

def analyze_transaction_amounts(transactions):
    """Analyze amount distributions and potential outliers."""

    valid = prepare_valid_transactions(
        transactions
    )

    if valid.empty:

        raise ValueError(
            "No valid transactions available for amount analysis."
        )

    # -----------------------------------------------------
    # Overall descriptive statistics
    # -----------------------------------------------------

    overall = (
        valid["amount"]
        .describe()
        .rename_axis("statistic")
        .reset_index(name="amount")
    )

    shape_statistics = pd.DataFrame(
        {
            "statistic": ["skewness", "kurtosis"],
            "amount": [
                valid["amount"].skew(),
                valid["amount"].kurt(),
            ],
        }
    )

    overall = pd.concat(
        [overall, shape_statistics],
        ignore_index=True,
    )

    save_report(
        overall,
        "amount_descriptive_statistics.csv"
    )

    # -----------------------------------------------------
    # Class-wise descriptive statistics
    # -----------------------------------------------------

    by_class = valid.groupby(
        "is_fraud"
    )["amount"].agg(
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

    grouped_amounts = valid.groupby(
        "is_fraud"
    )["amount"]

    by_class["q25"] = (
        grouped_amounts.quantile(0.25)
    )

    by_class["q75"] = (
        grouped_amounts.quantile(0.75)
    )

    by_class["iqr"] = (
        by_class["q75"] - by_class["q25"]
    )

    save_report(
        by_class.reset_index(),
        "amount_statistics_by_class.csv"
    )

    # -----------------------------------------------------
    # Global IQR outlier analysis
    # -----------------------------------------------------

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

    outlier_summary["class_name"] = (
        outlier_summary["is_fraud"]
        .map({
            0: "Legitimate",
            1: "Fraud",
        })
    )

    save_report(
        outlier_summary,
        "amount_outlier_analysis.csv"
    )

    print("\nOVERALL AMOUNT STATISTICS")

    print(overall)

    print("\nAMOUNT STATISTICS BY FRAUD CLASS")

    print(by_class)

    print("\nGLOBAL IQR OUTLIER BOUNDS")

    print(f"Lower bound: {lower_bound:.2f}")

    print(f"Upper bound: {upper_bound:.2f}")

    print("\nIQR OUTLIER SUMMARY")

    print(
        outlier_summary.to_string(index=False)
    )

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

    # -----------------------------------------------------
    # Hourly transaction activity
    # -----------------------------------------------------

    hourly = prepare_hourly_data(
        transactions
    )

    hourly_distribution = (
        hourly.groupby("transaction_hour")
        .size()
        .reindex(EXPECTED_HOURS, fill_value=0)
        .rename_axis("transaction_hour")
        .reset_index(name="transaction_count")
    )

    save_report(
        hourly_distribution,
        "hourly_transaction_distribution.csv"
    )

    print("\nHOURLY TRANSACTION DISTRIBUTION")

    print(
        hourly_distribution.to_string(index=False)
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

    # -----------------------------------------------------
    # Overall fraud comparison
    # -----------------------------------------------------

    fraud_comparison = valid.groupby(
        "is_fraud"
    ).agg(

        transaction_count=(
            "transaction_id",
            "count"
        ),

        average_amount=(
            "amount",
            "mean"
        ),

        median_amount=(
            "amount",
            "median"
        ),

        unique_users=(
            "sender_user_id",
            "nunique"
        ),

    )

    save_report(
        fraud_comparison.reset_index(),
        "fraud_behaviour_comparison.csv"
    )

    # -----------------------------------------------------
    # Fraud rates across categorical variables
    # -----------------------------------------------------

    categorical_columns = [
        "transaction_type",
        "payment_channel",
        "transaction_status",
    ]

    fraud_rate_reports = {}

    for column in categorical_columns:

        result = (
            valid.groupby(
                column,
                dropna=False
            )
            .agg(
                total_transactions=(
                    "transaction_id",
                    "count"
                ),
                fraud_transactions=(
                    "is_fraud",
                    "sum"
                ),
            )
            .reset_index()
        )

        result["fraud_rate_percentage"] = (
            result["fraud_transactions"]
            / result["total_transactions"]
            * 100
        ).round(2)

        result = add_fraud_rate_confidence_intervals(result)

        fraud_rate_reports[column] = result

        save_report(
            result,
            f"fraud_rate_by_{column}.csv"
        )

    # -----------------------------------------------------
    # Hourly fraud rate and volume
    # -----------------------------------------------------

    valid = prepare_hourly_data(valid)

    hourly_fraud = (
        valid.groupby("transaction_hour")
        .agg(
            total_transactions=(
                "transaction_id",
                "count"
            ),
            fraud_transactions=(
                "is_fraud",
                "sum"
            ),
        )
        .reindex(EXPECTED_HOURS, fill_value=0)
        .rename_axis("transaction_hour")
        .reset_index()
    )

    hourly_fraud["fraud_rate_percentage"] = (
        hourly_fraud["fraud_transactions"]
        .div(
            hourly_fraud["total_transactions"].replace(
                0,
                np.nan
            )
        )
        * 100
    ).round(2)

    hourly_fraud = add_fraud_rate_confidence_intervals(
        hourly_fraud
    )

    save_report(
        hourly_fraud,
        "hourly_fraud_analysis.csv"
    )

    # -----------------------------------------------------
    # Fraud by transaction type and class
    # -----------------------------------------------------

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

    # -----------------------------------------------------
    # Fraud by payment channel and class
    # -----------------------------------------------------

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

        print(
            result.to_string(index=False)
        )

    print("\nHOURLY FRAUD ANALYSIS")

    print(
        hourly_fraud.to_string(index=False)
    )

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
            total_transactions=(
                "transaction_id",
                "count"
            ),
            total_amount=(
                "amount",
                "sum"
            ),
            average_amount=(
                "amount",
                "mean"
            ),
            fraud_transactions=(
                "is_fraud",
                "sum"
            ),
        )
        .reset_index()
    )

    user_activity["fraud_rate_percentage"] = (
        user_activity["fraud_transactions"]
        / user_activity["total_transactions"]
        * 100
    ).round(2)

    user_activity = add_fraud_rate_confidence_intervals(
        user_activity
    )

    save_report(
        user_activity,
        "user_transaction_behaviour.csv"
    )

    # -----------------------------------------------------
    # User-level fraud concentration
    # -----------------------------------------------------

    user_activity = user_activity.sort_values(
        "fraud_transactions",
        ascending=False
    )

    fraud_user_summary = user_activity[
        user_activity["fraud_transactions"] > 0
    ].copy()

    fraud_user_summary = fraud_user_summary[
        [
            "sender_user_id",
            "total_transactions",
            "fraud_transactions",
            "fraud_rate_percentage",
        ]
    ]

    save_report(
        fraud_user_summary,
        "fraud_activity_by_user.csv"
    )

    print("\nUSER-LEVEL BEHAVIOUR SUMMARY")

    numeric_summary = user_activity[
        [
            "total_transactions",
            "total_amount",
            "average_amount",
            "fraud_transactions",
            "fraud_rate_percentage",
        ]
    ].describe().T

    print(numeric_summary.to_string())

    print("\nUSERS WITH FRAUD ACTIVITY")

    print(
        fraud_user_summary.head(10).to_string(
            index=False
        )
    )

    return user_activity


# =========================================================
# 12. CORRELATION ANALYSIS
# =========================================================

def analyze_correlations(transactions):
    """Analyze numerical feature relationships and target associations."""

    numeric = transactions.select_dtypes(
        include=np.number
    )

    # Remove identifier columns from numerical analysis.

    numeric = numeric.drop(
        columns=[
            column
            for column in IDENTIFIER_COLUMNS
            if column in numeric.columns
        ],
        errors="ignore"
    )

    # Exclude target from feature-to-feature correlation.

    feature_columns = [
        column
        for column in numeric.columns
        if column != "is_fraud"
    ]

    feature_numeric = numeric[
        feature_columns
    ]

    if feature_numeric.empty:

        print(
            "\nNo suitable numerical feature columns available."
        )

        return pd.DataFrame()

    # -----------------------------------------------------
    # Feature-to-feature correlation
    # -----------------------------------------------------

    correlation = feature_numeric.corr(
        method="pearson"
    )

    save_report(
        correlation.rename_axis("feature").reset_index(),
        "numerical_correlation_matrix.csv"
    )

    if len(feature_columns) < 2:
        note = (
            "Only one numeric predictor is available after excluding identifiers. "
            "The matrix diagonal is not evidence of a feature relationship. "
            "Categorical fraud-rate comparisons are reported separately; "
            "this EDA does not infer causal or statistically significant effects."
        )
        save_report(
            pd.DataFrame(
                [{
                    "analysis": "numeric_feature_correlation",
                    "status": "limited_scope",
                    "feature_count": len(feature_columns),
                    "note": note,
                }]
            ),
            "correlation_analysis_notes.csv",
        )
        print(f"\nCORRELATION SCOPE NOTE: {note}")

    print("\nNUMERICAL FEATURE CORRELATION MATRIX")

    print(
        correlation.round(3)
    )

    # -----------------------------------------------------
    # Feature-to-target correlation
    # -----------------------------------------------------

    if "is_fraud" in numeric.columns:

        target_data = numeric[
            feature_columns + ["is_fraud"]
        ].corr(method="pearson")

        target_correlation = (
            target_data["is_fraud"]
            .drop("is_fraud")
            .rename("correlation_with_fraud")
            .reset_index()
            .rename(
                columns={
                    "index": "feature"
                }
            )
        )

        target_correlation = (
            target_correlation.sort_values(
                "correlation_with_fraud",
                key=lambda values: values.abs(),
                ascending=False
            )
        )

        save_report(
            target_correlation,
            "feature_target_correlation.csv"
        )

        print("\nFEATURE-TO-FRAUD CORRELATION")

        print(
            target_correlation.to_string(index=False)
        )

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

    valid = prepare_valid_transactions(valid)

    valid["class_name"] = (
        valid["is_fraud"]
        .map({
            0: "Legitimate",
            1: "Fraud",
        })
    )

    # -----------------------------------------------------
    # Chart 01: Fraud class distribution
    # -----------------------------------------------------

    fig = px.bar(
        class_counts,
        x="class_name",
        y="transaction_count",
        color="class_name",
        text="percentage",
        title="Transaction Class Distribution",
        labels={
            "class_name": "Transaction Class",
            "transaction_count": "Transactions",
            "percentage": "Percentage (%)",
        },
        hover_data={
            "transaction_count": True,
            "percentage": ":.2f",
        },
    )

    fig.update_traces(
        texttemplate="%{text:.2f}%",
        textposition="outside"
    )

    fig.update_layout(
        showlegend=False,
        yaxis_title="Transaction Count",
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
            color="fraud_scenario",
            text="percentage",
            title="Fraud Transactions by Scenario",
            labels={
                "fraud_scenario": "Fraud Scenario",
                "transaction_count": "Fraud Transactions",
                "percentage": "Percentage (%)",
            },
        )

        fig.update_traces(
            texttemplate="%{text:.2f}%",
            textposition="outside"
        )

        fig.update_layout(
            showlegend=False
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
        color="class_name",
        nbins=60,
        marginal="box",
        barmode="overlay",
        opacity=0.65,
        title="Transaction Amount Distribution: Fraud vs Legitimate",
        labels={
            "amount": "Transaction Amount (INR)",
            "count": "Transaction Count",
            "class_name": "Transaction Class",
        },
    )

    fig.update_layout(
        xaxis_title="Transaction Amount (INR)",
        yaxis_title="Transaction Count",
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
        .dropna(subset=["transaction_hour"])
        .groupby(
            ["transaction_hour", "class_name"]
        )
        .size()
        .reset_index(name="transaction_count")
    )

    fig = px.line(
        hourly,
        x="transaction_hour",
        y="transaction_count",
        color="class_name",
        markers=True,
        title="Hourly Transaction Activity by Fraud Class",
        labels={
            "transaction_hour": "Hour of Day",
            "transaction_count": "Transaction Count",
            "class_name": "Transaction Class",
        },
    )

    fig.update_xaxes(
        tickmode="linear",
        dtick=1
    )

    fig.write_html(
        OUTPUT_DIR / "04_hourly_transaction_activity.html"
    )

    # -----------------------------------------------------
    # Chart 05: Transaction type by fraud class
    # -----------------------------------------------------

    type_data = (
        valid.groupby(
            ["transaction_type", "class_name"]
        )
        .size()
        .reset_index(name="transaction_count")
    )

    fig = px.bar(
        type_data,
        x="transaction_type",
        y="transaction_count",
        color="class_name",
        barmode="group",
        title="Transaction Types by Fraud Class",
        labels={
            "transaction_type": "Transaction Type",
            "transaction_count": "Transaction Count",
            "class_name": "Transaction Class",
        },
        text="transaction_count",
    )

    fig.write_html(
        OUTPUT_DIR / "05_transaction_type_by_fraud.html"
    )

    # -----------------------------------------------------
    # Chart 06: Fraud rate by payment channel
    # -----------------------------------------------------

    channel_data = fraud_rate_reports[
        "payment_channel"
    ].copy()

    fig = px.bar(
        channel_data,
        x="payment_channel",
        y="fraud_rate_percentage",
        text="fraud_rate_percentage",
        custom_data=[
            "total_transactions",
            "fraud_transactions",
        ],
        title="Fraud Rate by Payment Channel (95% Wilson intervals)",
        labels={
            "payment_channel": "Payment Channel",
            "fraud_rate_percentage": "Fraud Rate (%)",
        },
    )

    fig = add_fraud_rate_error_bars(fig, channel_data)

    fig.update_traces(
        texttemplate="%{y:.2f}%",
        textposition="outside",
        hovertemplate=(
            "Channel: %{x}<br>"
            "Fraud rate: %{y:.2f}%<br>"
            "Total transactions: %{customdata[0]}<br>"
            "Fraud transactions: %{customdata[1]}"
            "<extra></extra>"
        ),
    )

    fig.write_html(
        OUTPUT_DIR / "06_fraud_rate_by_channel.html"
    )

    # -----------------------------------------------------
    # Chart 07: Fraud rate by transaction type
    # -----------------------------------------------------

    type_rate = fraud_rate_reports[
        "transaction_type"
    ].copy()

    fig = px.bar(
        type_rate,
        x="transaction_type",
        y="fraud_rate_percentage",
        text="fraud_rate_percentage",
        custom_data=[
            "total_transactions",
            "fraud_transactions",
        ],
        title="Fraud Rate by Transaction Type (95% Wilson intervals)",
        labels={
            "transaction_type": "Transaction Type",
            "fraud_rate_percentage": "Fraud Rate (%)",
        },
    )

    fig = add_fraud_rate_error_bars(fig, type_rate)

    fig.update_traces(
        texttemplate="%{y:.2f}%",
        textposition="outside",
        hovertemplate=(
            "Transaction type: %{x}<br>"
            "Fraud rate: %{y:.2f}%<br>"
            "Total transactions: %{customdata[0]}<br>"
            "Fraud transactions: %{customdata[1]}"
            "<extra></extra>"
        ),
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
        custom_data=[
            "total_transactions",
            "fraud_transactions",
        ],
        title="Hourly Fraud Rate (95% Wilson intervals)",
        labels={
            "transaction_hour": "Hour of Day",
            "fraud_rate_percentage": "Fraud Rate (%)",
        },
    )

    fig = add_fraud_rate_error_bars(fig, hourly_fraud)

    fig.update_xaxes(
        tickmode="linear",
        dtick=1
    )

    fig.update_traces(
        hovertemplate=(
            "Hour: %{x}:00<br>"
            "Fraud rate: %{y:.2f}%<br>"
            "Total transactions: %{customdata[0]}<br>"
            "Fraud transactions: %{customdata[1]}"
            "<extra></extra>"
        ),
    )

    fig.write_html(
        OUTPUT_DIR / "08_hourly_fraud_rate.html"
    )

    # -----------------------------------------------------
    # Chart 09: Amount outlier comparison
    # -----------------------------------------------------

    fig = px.bar(
        outlier_summary,
        x="class_name",
        y="outlier_percentage",
        color="class_name",
        text="outlier_percentage",
        title="Amount Outlier Percentage by Fraud Class",
        labels={
            "class_name": "Transaction Class",
            "outlier_percentage": "Outlier Percentage (%)",
        },
    )

    fig.update_traces(
        texttemplate="%{y:.2f}%",
        textposition="outside"
    )

    fig.update_layout(
        showlegend=False
    )

    fig.write_html(
        OUTPUT_DIR / "09_amount_outlier_comparison.html"
    )

    # -----------------------------------------------------
    # Chart 10: Fraud rate by transaction status
    # -----------------------------------------------------

    status_rate = fraud_rate_reports[
        "transaction_status"
    ].copy()

    fig = px.bar(
        status_rate,
        x="transaction_status",
        y="fraud_rate_percentage",
        text="fraud_rate_percentage",
        custom_data=[
            "total_transactions",
            "fraud_transactions",
        ],
        title="Fraud Rate by Transaction Status (95% Wilson intervals)",
        labels={
            "transaction_status": "Transaction Status",
            "fraud_rate_percentage": "Fraud Rate (%)",
        },
    )

    fig = add_fraud_rate_error_bars(fig, status_rate)

    fig.update_traces(
        texttemplate="%{y:.2f}%",
        textposition="outside",
        hovertemplate=(
            "Status: %{x}<br>"
            "Fraud rate: %{y:.2f}%<br>"
            "Total transactions: %{customdata[0]}<br>"
            "Fraud transactions: %{customdata[1]}"
            "<extra></extra>"
        ),
    )

    fig.write_html(
        OUTPUT_DIR / "10_fraud_rate_by_status.html"
    )

    # -----------------------------------------------------
    # Chart 11: Logarithmic transaction amount distribution
    # -----------------------------------------------------

    positive_amounts = valid[
        valid["amount"] > 0
    ].copy()

    fig = px.histogram(
        positive_amounts,
        x="amount",
        color="class_name",
        nbins=60,
        barmode="overlay",
        opacity=0.65,
        log_x=True,
        title="Transaction Amount Distribution (Logarithmic Scale)",
        labels={
            "amount": "Transaction Amount (INR, Log Scale)",
            "class_name": "Transaction Class",
            "count": "Transaction Count",
        },
    )

    fig.write_html(
        OUTPUT_DIR / "11_log_transaction_amount_distribution.html"
    )

    # -----------------------------------------------------
    # Chart 12: Fraud scenario by transaction hour
    # -----------------------------------------------------

    scenario_hourly = (
        transactions[
            transactions["is_fraud"] == 1
        ]
        .dropna(subset=["timestamp", "fraud_scenario"])
        .assign(
            transaction_hour=lambda df: (
                df["timestamp"].dt.hour
            )
        )
        .groupby(
            ["transaction_hour", "fraud_scenario"]
        )
        .size()
        .reset_index(name="fraud_transactions")
    )

    fig = px.bar(
        scenario_hourly,
        x="transaction_hour",
        y="fraud_transactions",
        color="fraud_scenario",
        barmode="stack",
        title="Fraud Scenarios Across Transaction Hours",
        labels={
            "transaction_hour": "Hour of Day",
            "fraud_transactions": "Fraud Transactions",
            "fraud_scenario": "Fraud Scenario",
        },
    )

    fig.update_xaxes(
        tickmode="linear",
        dtick=1
    )

    fig.write_html(
        OUTPUT_DIR / "12_fraud_scenarios_by_hour.html"
    )

    print(
        "\nAll interactive visualizations exported successfully."
    )


# =========================================================
# 14. MAIN EXECUTION
# =========================================================

def main():

    print("=" * 65)

    print("UPI FRAUD INTELLIGENCE PLATFORM")

    print("PHASE 03: INITIAL EDA AND DATA QUALITY ASSESSMENT")

    print("=" * 65)

    # -----------------------------------------------------
    # Load datasets
    # -----------------------------------------------------

    datasets = load_datasets()

    transactions = datasets["transactions"]

    # -----------------------------------------------------
    # Dataset profiling
    # -----------------------------------------------------

    profile_datasets(datasets)

    # -----------------------------------------------------
    # Missing-value analysis
    # -----------------------------------------------------

    analyze_missing_values(datasets)

    analyze_transaction_nulls_by_type(
        transactions
    )

    # -----------------------------------------------------
    # Transaction quality
    # -----------------------------------------------------

    transaction_quality_checks(
        transactions
    )

    # -----------------------------------------------------
    # Fraud distribution
    # -----------------------------------------------------

    class_counts, scenario_counts = (
        analyze_fraud_distribution(
            transactions
        )
    )

    # -----------------------------------------------------
    # Amount statistics
    # -----------------------------------------------------

    overall, by_class, outlier_summary = (
        analyze_transaction_amounts(
            transactions
        )
    )

    # -----------------------------------------------------
    # Transaction behaviour
    # -----------------------------------------------------

    analyze_transaction_behaviour(
        transactions
    )

    # -----------------------------------------------------
    # Fraud behaviour
    # -----------------------------------------------------

    (
        fraud_comparison,
        fraud_rate_reports,
        hourly_fraud,
    ) = analyze_fraud_behaviour(
        transactions
    )

    # -----------------------------------------------------
    # User behaviour
    # -----------------------------------------------------

    analyze_user_behaviour(
        transactions
    )

    # -----------------------------------------------------
    # Correlation analysis
    # -----------------------------------------------------

    analyze_correlations(
        transactions
    )

    # -----------------------------------------------------
    # Visualizations
    # -----------------------------------------------------

    create_visualizations(
        transactions,
        class_counts,
        scenario_counts,
        outlier_summary,
        fraud_rate_reports,
        hourly_fraud,
    )

    # -----------------------------------------------------
    # Completion
    # -----------------------------------------------------

    print("\n" + "=" * 65)

    print("PHASE 03 ANALYSIS COMPLETED SUCCESSFULLY")

    print(f"Reports saved to: {OUTPUT_DIR}")

    print("=" * 65)


if __name__ == "__main__":

    main()
