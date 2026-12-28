# Phase 03: EDA and Data Quality

## Status

Complete for the current synthetic dataset and EDA implementation. The script was executed with its report directory redirected to a temporary folder so existing report changes were not overwritten during validation. Refresh the committed report artifacts from the current script before publishing this phase.

## Scope and verified outputs

- Synthetic ecosystem: 5,000 users, 6,000 accounts, 7,000 devices, 300 merchants, 10,000 beneficiaries, and 20,000 transactions.
- Fraud labels: 19,000 legitimate transactions and 1,000 injected fraud transactions.
- EDA output: dataset profile, missingness and conditional-null analysis, transaction quality checks, class/scenario distributions, amount statistics and IQR comparison, transaction/user behavior, hourly analysis, numerical correlation notes, and 12 interactive Plotly charts.
- Latest isolated execution completed successfully and produced 37 outputs: 25 CSV reports and 12 HTML charts.

## Main findings

- Transaction data checks report no missing/duplicate transaction IDs, missing or invalid fraud labels, missing or non-numeric amounts, negative or zero amounts, non-finite amounts, invalid timestamps, missing fraud scenarios on fraud rows, or fraud scenarios on legitimate rows.
- P2P has receiver accounts and no merchant IDs. P2M has merchant IDs and no receiver or beneficiary IDs.
- Some P2P rows have no beneficiary ID by design when the receiver is not a saved active beneficiary.
- Transaction amounts are strongly right-skewed (skewness about 7.82); the maximum is 100,000. Global IQR outlier rates are 8.9% for legitimate rows and 16.7% for fraud rows.
- P2P fraud rate is 5.24% and P2M is 4.42% in this generated dataset. Channel rates range from 4.90% to 5.14%. These are descriptive synthetic results, not real-world UPI findings.
- Wilson 95% intervals are included with category and hourly fraud-rate summaries. They describe uncertainty in each rate; they do not establish causal effects or perform pairwise significance tests.
- Only `amount` is a numeric predictor after identifier fields are removed. The numeric correlation matrix is therefore not a useful feature-to-feature analysis; categorical comparisons are reported separately.

## Chart inventory

1. Fraud class distribution.
2. Fraud scenario distribution.
3. Transaction amount distribution by class.
4. Hourly transaction activity by class (counts).
5. Transaction type by fraud class (counts).
6. Fraud rate by payment channel with Wilson intervals.
7. Fraud rate by transaction type with Wilson intervals.
8. Hourly fraud rate with Wilson intervals.
9. Amount IQR outlier percentage by class.
10. Fraud rate by transaction status with Wilson intervals.
11. Transaction amount distribution on a logarithmic x-axis.
12. Fraud scenario counts by transaction hour.

Count charts should not be interpreted as rates. Hourly patterns and category differences are descriptive; no real-world or causal claims are supported by this synthetic dataset.

## Acceptance criteria

- [x] EDA loads the expected generated datasets and fails clearly when required inputs are absent.
- [x] Transaction quality checks cover identifiers, labels, numeric amounts, timestamps, fraud metadata, transaction types, and P2P/P2M relationship rules.
- [x] Missing relationship fields are analyzed conditionally and not automatically imputed.
- [x] Fraud class and scenario distributions reconcile to 20,000 total transactions and 1,000 fraud rows.
- [x] Amount statistics are exported as one value per statistic; skewness and kurtosis are not repeated on unrelated rows.
- [x] Category and hourly fraud rates include Wilson 95% intervals.
- [x] The script runs end-to-end without replacing existing report artifacts during validation.
- [x] The data dictionary records column meanings, structural nulls, labels, and leakage boundaries.
- [x] The README tracker identifies Phase 03 as complete and Phase 04 as the next planned phase.

## Known limitations

- The data and all observed relationships are synthetic and reflect configured generation and injection rules.
- Wilson intervals quantify binomial rate uncertainty but do not account for repeated transactions from the same user or dependence introduced by scenario injection.
- No pairwise hypothesis tests or causal analysis are performed.
- The feature-to-fraud Pearson result is a weak univariate association and is not a model-quality estimate.
- Entity-level referential-integrity validation is performed by the data-generation validation workflow; this EDA report adds transaction-shape checks but does not replace that validator.

## Next phase

Proceed to Phase 04, PostgreSQL database engineering, using the validated generated tables and the data dictionary. Keep model target fields separate from transaction-time features.
