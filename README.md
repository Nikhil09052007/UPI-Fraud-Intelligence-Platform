# UPI Fraud Intelligence Platform

### An End-to-End Intelligent System for UPI Transaction Monitoring, Fraud Detection, Risk Assessment and Investigation

\<p align="center">   \<img src="[https://img.shields.io/badge/Python-3.12-blue?logo=python](https://img.shields.io/badge/Python-3.12-blue?logo=python)" />   \<img src="[https://img.shields.io/badge/Status-In%20Development-orange](https://img.shields.io/badge/Status-In%20Development-orange)" />   \<img src="[https://img.shields.io/badge/Architecture-Modular%20Monolith-purple](https://img.shields.io/badge/Architecture-Modular%20Monolith-purple)" />   \<img src="[https://img.shields.io/badge/Data-Synthetic-lightgrey](https://img.shields.io/badge/Data-Synthetic-lightgrey)" /> \</p>

---

## 1. Project Overview

The **UPI Fraud Intelligence Platform** is an end-to-end data engineering, machine learning and fraud intelligence project designed to simulate how a modern digital payment ecosystem can monitor transactions, identify suspicious behaviour, evaluate fraud risks and support investigation.

The project aims to go beyond conventional fraud detection models that simply classify transactions as fraudulent or legitimate.

Instead, it focuses on developing a complete operational workflow that connects synthetic data generation, data validation, database management, transaction processing, machine learning, explainable AI, risk intelligence and interactive monitoring.

The system simulates a UPI-like ecosystem containing users, bank accounts, devices, merchants, beneficiaries and financial transactions.

Using this simulated environment, the platform is being developed to identify suspicious transaction patterns and provide meaningful information to support fraud investigation.

**Important:** All generated records currently used in the project are synthetic. They do not represent actual UPI transactions, bank customers or financial institutions.

## 2. Problem Statement

Digital payment systems generate large volumes of transactions every day. Detecting fraudulent activities within such environments is challenging because suspicious behaviour can take different forms.

Examples include:

- Unusual transaction amounts.
- Rapid successive transactions.
- Transactions from unfamiliar devices.
- Suspicious beneficiary relationships.
- Unusual merchant interactions.
- Abnormal transaction frequency.
- Sudden changes in user spending behaviour.
- Multiple suspicious transactions involving related accounts.

Traditional rule-based fraud detection systems can identify known suspicious patterns but may struggle with evolving and complex fraud behaviour.

Machine learning can help identify patterns from historical transaction data, while explainable AI can provide additional insight into why a transaction received a particular risk assessment.

This project aims to combine these capabilities into one integrated fraud intelligence platform.

## 3. Project Objectives

The primary objectives are:

1. Build a realistic synthetic UPI ecosystem.
2. Generate interconnected entities and transaction records.
3. Simulate multiple fraudulent transaction scenarios.
4. Establish reliable data validation and quality assessment mechanisms.
5. Develop a structured data ingestion pipeline.
6. Store operational transaction data in PostgreSQL.
7. Perform exploratory data analysis and behavioural analysis.
8. Develop SQL-based analytical workflows.
9. Engineer meaningful, prediction-time-available fraud detection features.
10. Develop and evaluate machine learning models.
11. Implement explainable AI for model interpretability.
12. Develop transaction-level risk scoring and decision mechanisms.
13. Build APIs for transaction processing and fraud prediction.
14. Develop an investigation-oriented dashboard.
15. Implement monitoring, feedback and auditability.
16. Containerize and deploy the application.

## 4. System Architecture

The project follows a **Modular Monolith Architecture**.

Different functional components are organized into separate modules while remaining part of a unified application.

The architecture is designed to maintain separation of responsibilities and make individual components easier to develop, test and maintain.

### High-Level System Workflow

```text
                    UPI FRAUD INTELLIGENCE PLATFORM
                                  |
                                  v
                       SYNTHETIC UPI ECOSYSTEM
                                  |
             +--------------------+--------------------+
             |                    |                    |
           Users               Accounts              Devices
             |                    |                    |
             +--------------------+--------------------+
                                  |
                       Merchants / Beneficiaries
                                  |
                                  v
                         TRANSACTION GENERATION
                                  |
                                  v
                         FRAUD SCENARIO INJECTION
                                  |
                                  v
                           DATA VALIDATION
                                  |
                                  v
                      DATA INGESTION / PROCESSING
                                  |
                                  v
                             POSTGRESQL
                          SYSTEM OF RECORD
                                  |
                 +----------------+----------------+
                 |                                 |
                 v                                 v
            SQL ANALYTICS                    DATA PROCESSING
                 |                                 |
                 +----------------+----------------+
                                  |
                                  v
                         FEATURE ENGINEERING
                                  |
                                  v
                         MACHINE LEARNING
                                  |
                                  v
                         FRAUD PREDICTION
                                  |
                                  v
                      PREDICTION PERSISTENCE
                                  |
                                  v
                        RISK INTELLIGENCE
                                  |
                     +------------+------------+
                     |                         |
                     v                         v
                EXPLAINABLE AI             RISK SCORING
                     |                         |
                     +------------+------------+
                                  |
                                  v
                       INVESTIGATION SYSTEM
                                  |
                                  v
                       STREAMLIT DASHBOARD
                                  |
                                  v
                     FEEDBACK / AUDIT / MONITORING
                                  |
                                  v
                       MODEL AND DATA IMPROVEMENT
```

*This represents the intended end-to-end architecture. Only the components explicitly identified in the development progress section are currently implemented and validated.*

### Architectural Principles

The intended production-oriented design follows these principles:

- PostgreSQL will act as the primary system of record.
- Original transaction records must remain separate from model predictions and risk decisions.
- Model predictions, risk scores, investigation actions and feedback will be stored separately.
- CSV and Parquet files may be used as generated-data and analytical artifacts, but not as the production runtime database.
- Feature generation must respect the information available at the time of transaction prediction.
- The platform will maintain auditability and reproducibility throughout the transaction lifecycle.

## 5. Technology Stack

The project is designed around the following technologies.

| Technology   | Responsibility                             |
| ------------ | ------------------------------------------ |
| Python 3.12  | Primary programming language               |
| uv           | Dependency and environment management      |
| NumPy        | Numerical operations and random generation |
| Pandas       | Structured data manipulation and analysis  |
| PyYAML       | Configuration management                   |
| Faker        | Synthetic data generation                  |
| PostgreSQL   | Primary operational database               |
| SQLAlchemy   | Database ORM                               |
| Alembic      | Database migrations                        |
| FastAPI      | Backend API development                    |
| Scikit-learn | Machine learning                           |
| XGBoost      | Gradient boosting                          |
| LightGBM     | Gradient boosting                          |
| SHAP         | Explainable AI                             |
| Streamlit    | Interactive dashboard                      |
| Plotly       | Interactive data visualization             |
| MLflow       | Experiment tracking and model management   |
| Pytest       | Automated testing                          |
| Docker       | Containerization and deployment            |

The technologies listed above represent the project's intended stack. Their implementation will be documented as each component is developed.

## 6. Project Development Progress

Development is organized into sequential phases.

Each phase will be considered complete only after its implementation, validation and corresponding technical documentation are finished.

| Phase | Description                                           | Status      |
| ----- | ----------------------------------------------------- | ----------- |
| 01    | Synthetic UPI Ecosystem and Data Generation           | Completed   |
| 02    | Fraud Scenario Injection and Validation               | Completed   |
| 03    | Initial EDA and Data Quality Assessment               | Completed   |
| 04    | PostgreSQL Database Design and Integration            | Planned     |
| 05    | SQL Analytics and Behavioural Analysis                | Planned     |
| 06    | Feature Engineering and ML Dataset Construction       | Planned     |
| 07    | Machine Learning Development and Evaluation           | Planned     |
| 08    | Explainable AI                                        | Planned     |
| 09    | Risk Intelligence and Scoring                         | Planned     |
| 10    | FastAPI Transaction Processing and Prediction Service | Planned     |
| 11    | Fraud Investigation System                            | Planned     |
| 12    | Streamlit Dashboard                                   | Planned     |
| 13    | Monitoring, Feedback and Model Lifecycle              | Planned     |
| 14    | Automated Testing and Quality Assurance               | Planned     |
| 15    | Docker, Deployment and Final Integration              | Planned     |

---

## 7. Current Implementation

### 7.1 Phase 01 — Synthetic UPI Ecosystem and Data Generation

**Status: Completed**

The first implementation phase established the entities participating in the simulated UPI environment and generated interconnected datasets.

The generated ecosystem consists of:

| Dataset       | Generated Records |
| ------------- | ----------------: |
| Users         |             5,000 |
| Bank Accounts |             6,000 |
| Devices       |             7,000 |
| Merchants     |               300 |
| Beneficiaries |            10,000 |
| Transactions  |            20,000 |

**Total generated records across all datasets: 48,300.**

#### Configuration-Driven Generation

The generation process uses:

`configs/data_generation.yaml`

The configuration centralizes generation parameters such as:

- Random seed.
- Target entity counts.
- Entity-specific generation parameters.
- Transaction generation targets.
- Fraud ratio targets.

The configured random seed is `42`.

Example:

```python
import numpy as np

rng = np.random.default_rng(42)
```

This supports reproducible generation when the same configuration and generation sequence are used.

#### Implemented Components

**A. User Generator**

File:

`src/upi_fraud/data_generation/generators/user_generator.py`

Generates synthetic user records for the simulated payment ecosystem.

Generated information includes:

- User identifiers.
- Age.
- Location.
- Registration dates.

**Generated records:** 5,000 users.

**B. Account Generator**

File:

`src/upi_fraud/data_generation/generators/account_generator.py`

Generates synthetic bank account records associated with previously generated users.

Important characteristics:

- Unique account identifiers.
- Account-to-user relationships.
- One to three accounts per user under the generation rules.
- Valid user references.

**Generated records:** 6,000 accounts.

**C. Device Generator**

File:

`src/upi_fraud/data_generation/generators/device_generator.py`

Generates device records associated with users.

Device information supports future device ownership, device novelty and suspicious-device analysis.

**Generated records:** 7,000 devices.

**D. Merchant Generator**

File:

`src/upi_fraud/data_generation/generators/merchant_generator.py`

Generates merchant records participating in the simulated UPI environment.

These records support merchant-level transaction relationships and future merchant behavioural analysis.

**Generated records:** 300 merchants.

**E. Beneficiary Generator**

File:

`src/upi_fraud/data_generation/generators/beneficiary_generator.py`

Generates beneficiary records representing recipient relationships within the payment ecosystem.

These relationships support future beneficiary-level behavioural and fraud analysis.

**Generated records:** 10,000 beneficiaries.

**F. Transaction Generator**

File:

`src/upi_fraud/data_generation/generators/transaction_generator.py`

Generates transaction records connecting the previously generated entities.

The generated transaction information includes transaction identifiers, sender and receiver relationships, transaction amounts, timestamps, transaction types, payment channels and transaction statuses.

**Generated records:** 20,000 transactions.

#### Data Validation

File:

`src/upi_fraud/data_generation/validators/entity_validator.py`

The validation layer checks generated entities against structural and logical constraints.

Validation includes:

- Required fields.
- Missing values.
- Unique identifiers.
- Expected record counts.
- Allowed attribute values.
- Referential integrity.
- Entity relationships.

The generation pipeline validates the generated entities before exporting them.

#### Data Export

Generated datasets are exported to:

`data/raw/generated/`

The generated artifacts include:

```text
data/raw/generated/
│
├── users.csv
├── accounts.csv
├── devices.csv
├── merchants.csv
├── beneficiaries.csv
├── transactions_base.csv
├── transactions.csv
├── generation_metadata.json
└── validation_report.json
```

The two transaction files serve distinct purposes:

- `transactions_base.csv` preserves the transaction dataset before fraud injection.
- `transactions.csv` contains the transaction dataset after fraud injection.

The exact exported artifacts should be checked against the current repository when reproducing the pipeline.

### 7.2 Phase 02 — Fraud Scenario Injection and Validation

**Status: Completed**

After generating the synthetic UPI ecosystem, the next phase introduced controlled fraudulent transaction patterns.

The objective was to create a labelled dataset containing both legitimate and fraudulent transactions for subsequent analytical and machine-learning work.

#### Fraud Distribution

A total of 1,000 fraudulent transactions were introduced into the 20,000-transaction dataset.

| Class      | Transactions | Percentage |
| ---------- | -----------: | ---------: |
| Legitimate |       19,000 |        95% |
| Fraud      |        1,000 |         5% |
| **Total**  |   **20,000** |   **100%** |

#### Implemented Fraud Scenarios

| Fraud Scenario         | Transactions | Share of Fraud |
| ---------------------- | -----------: | -------------: |
| High Velocity          |          300 |            30% |
| Unusual Amount         |          250 |            25% |
| Unusual Device         |          200 |            20% |
| Unusual Timing         |          150 |            15% |
| Suspicious Beneficiary |          100 |            10% |
| **Total**              |    **1,000** |       **100%** |

**A. High-Velocity Fraud**

Simulates rapid successive transactions within a short time window.

Generation parameters included:

- 300 fraudulent transactions.
- 75 users.
- Four transactions per burst.
- Five-minute transaction window.

**B. Unusual-Amount Fraud**

Simulates transactions whose amounts deviate substantially from expected user behaviour.

Generation parameters included:

- 250 fraudulent transactions.
- 250 users.
- Minimum historical transaction count of three.
- Amount multiplier of five.
- MAD multiplier of six.
- Maximum generated amount of ₹100,000.

MAD refers to Median Absolute Deviation.

These are synthetic generation heuristics and are not calibrated real-world fraud thresholds.

**C. Unusual-Device Fraud**

Simulates fraudulent transactions involving devices that do not match the expected device ownership relationship.

Generation parameters included:

- 200 fraudulent transactions.
- 200 users.
- Device ownership validation.

**D. Unusual-Timing Fraud**

Simulates suspicious transactions occurring during unusual hours.

Generation parameters included:

- 150 fraudulent transactions.
- Preferred activity window: 07:00–22:59.
- Unusual activity window: 00:00–05:59.

**E. Suspicious-Beneficiary Fraud**

Simulates transactions involving suspicious beneficiary relationships.

Generation parameters included:

- 100 fraudulent transactions.
- 100 users.
- Beneficiary status and relationship validation.

#### Fraud Injection Validation

The fraud injection process was validated to ensure:

- The target fraud count was achieved.
- The total transaction count remained 20,000.
- Fraud labels were valid.
- Fraud scenario metadata was assigned correctly.
- Legitimate transactions did not receive fraud scenario metadata.
- Transaction identifiers remained unique.
- Entity relationships remained valid.
- Fraud injection scenarios selected previously legitimate transactions, preventing overlapping scenario assignments.

The resulting dataset preserves the original pre-injection transaction artifact separately from the labelled transaction dataset.

### 7.3 Phase 03 — Initial EDA and Data Quality Assessment

**Status: Completed — analysis, validation, visualization review and documentation accepted.**

Phase 03 investigates the structure, quality, statistical properties and behavioural patterns of the generated transaction ecosystem.

The objective is to understand the dataset before database-backed analytics, feature engineering and machine-learning development.

#### EDA Implementation

Main module:

`src/upi_fraud/analytics/exploratory_analysis.py`

Execution command:

```powershell
uv run python src/upi_fraud/analytics/exploratory_analysis.py
```

Output directory:

`reports/phase_03/`

The analysis currently covers the following areas.

#### A. Dataset Profiling

All seven generated datasets were loaded and profiled.

| Dataset           |   Rows | Columns |
| ----------------- | -----: | ------: |
| Users             |  5,000 |       5 |
| Accounts          |  6,000 |       5 |
| Devices           |  7,000 |       6 |
| Merchants         |    300 |       8 |
| Beneficiaries     | 10,000 |       4 |
| Transactions Base | 20,000 |      12 |
| Transactions      | 20,000 |      15 |

The profiling process examined:

- Dataset dimensions.
- Duplicate rows.
- Missing cells.
- Memory consumption.

No duplicate rows were reported in the previous successful analysis execution.

#### B. Missing-Value Analysis

Missing values were investigated across all generated datasets.

The analysis identified conditional missingness in transaction relationships.

| Transaction Type | Receiver Account Missing | Beneficiary Missing | Merchant Missing |
| ---------------- | -----------------------: | ------------------: | ---------------: |
| P2M              |                    5,929 |               5,929 |                0 |
| P2P              |                        0 |               2,176 |           14,071 |

These patterns are consistent with the current transaction-generation design:

- P2M transactions use merchant relationships.
- P2P transactions use receiver-account relationships.
- Some P2P transactions do not have a stored beneficiary relationship.
- Fraud scenario and fraud reason metadata are populated for fraudulent transactions, not legitimate transactions.

This analysis distinguishes expected structural missingness from potential data-quality defects.

#### C. Transaction Quality Assessment

The previous successful EDA execution reported the following checks:

| Quality Check                           | Result |
| --------------------------------------- | -----: |
| Total transactions                      | 20,000 |
| Duplicate transaction IDs               |      0 |
| Missing transaction IDs                 |      0 |
| Missing fraud labels                    |      0 |
| Invalid fraud labels                    |      0 |
| Missing amounts                         |      0 |
| Non-numeric amounts                     |      0 |
| Negative amounts                        |      0 |
| Zero amounts                            |      0 |
| Non-finite amounts                      |      0 |
| Invalid timestamps                      |      0 |
| Invalid transaction types               |      0 |
| P2P missing receiver accounts           |      0 |
| P2P transactions with merchant IDs      |      0 |
| P2M missing merchant IDs                |      0 |
| P2M transactions with receiver accounts |      0 |
| P2M transactions with beneficiary IDs   |      0 |
| Missing fraud scenarios for fraud       |      0 |
| Fraud scenarios on legitimate records   |      0 |

The reported values indicate that all implemented checks passed in that execution.

#### D. Fraud Distribution Analysis

The analysis examined:

- Legitimate versus fraudulent transaction counts.
- Fraud prevalence.
- Fraud scenario distribution.

The dataset contains a 95:5 legitimate-to-fraud class distribution.

This establishes class imbalance as an important consideration for future model development.

#### E. Transaction Amount Analysis

Statistical analysis was performed on transaction amounts.

Previously observed overall statistics:

| Statistic          |     Value |
| ------------------ | --------: |
| Count              |    20,000 |
| Mean               | ₹2,128.50 |
| Standard Deviation | ₹3,756.38 |
| Minimum            |     ₹3.09 |
| 25th Percentile    |   ₹449.16 |
| Median             | ₹1,014.81 |
| 75th Percentile    | ₹2,334.96 |
| Maximum            |  ₹100,000 |
| Skewness           |    7.8248 |
| Excess Kurtosis    |  117.0452 |

The analysis indicates a strongly right-skewed transaction amount distribution with heavy tails.

Amount statistics were also compared between legitimate and fraudulent transactions.

| Statistic          | Legitimate |      Fraud |
| ------------------ | ---------: | ---------: |
| Count              |     19,000 |      1,000 |
| Mean               |  ₹2,075.10 |  ₹3,143.12 |
| Median             |    ₹992.46 |  ₹1,674.58 |
| Standard Deviation |  ₹3,719.86 |  ₹4,270.03 |
| Maximum            |   ₹100,000 | ₹33,002.42 |

The IQR method was used to identify statistical outliers.

Previously calculated global upper outlier boundary:

`₹5,163.66`

| Class      | Outlier Transactions | Percentage |
| ---------- | -------------------: | ---------: |
| Legitimate |                1,691 |       8.9% |
| Fraud      |                  167 |      16.7% |

Outliers are not automatically classified as fraudulent and are not automatically removed.

#### F. Transaction Behaviour Analysis

Transaction behaviour was examined across:

- Transaction types.
- Payment channels.
- Transaction statuses.
- Hourly transaction activity.

This analysis provides a descriptive understanding of the simulated transaction ecosystem.

#### G. Fraud Behaviour Analysis

Fraud rates were calculated across transaction categories.

Previously observed fraud rates:

| Category      | Fraud Rate |
| ------------- | ---------: |
| P2M           |      4.42% |
| P2P           |      5.24% |
| MOBILE_NUMBER |      4.90% |
| QR_CODE       |      4.97% |
| UPI_ID        |      5.14% |
| Failed        |      6.23% |
| Pending       |      5.16% |
| Success       |      4.95% |

The analysis also calculated confidence intervals for category-level fraud rates.

These results are descriptive findings from the synthetic dataset. They do not establish causal relationships or real-world UPI fraud behaviour.

Transaction status requires additional prediction-time availability review before it can be considered as an ML feature.

#### H. Hourly Fraud Analysis

Fraud rates were calculated for each hour of the day.

Some previously observed results:

| Hour  | Fraud Rate |
| ----- | ---------: |
| 00:00 |      8.41% |
| 03:00 |      7.94% |
| 05:00 |      8.23% |
| 09:00 |      3.49% |
| 14:00 |      2.76% |
| 19:00 |      3.34% |

Higher early-morning fraud rates are consistent with the unusual-timing injection scenario.

Further investigation is required to compare original and modified timestamps and isolate scenario-specific effects.

#### I. User-Level Behaviour Analysis

Transactions were aggregated by sender user to investigate user-level activity.

Previously observed results:

| Metric                        |   Value |
| ----------------------------- | ------: |
| Users with transactions       |   4,562 |
| Average transactions per user |   4.384 |
| Median transactions per user  |       4 |
| Maximum transactions per user |      14 |
| Average user-level fraud rate | 5.1356% |
| Maximum user-level fraud rate |    100% |

The analysis also identified users with multiple fraudulent transactions.

User-level fraud rates are descriptive and must be interpreted alongside each user's transaction count. They do not establish that an individual is a real-world fraudster.

#### J. Correlation Analysis

The numerical correlation analysis was conducted after excluding identifiers and inappropriate fields.

Only one numerical predictor, `amount`, was available in the selected correlation scope.

Previously observed Pearson correlation:

`amount` versus `is_fraud`: **0.061968**

This indicates a weak positive linear association.

The result does not rule out nonlinear relationships or the potential usefulness of amount when combined with behavioural features.

Fraud labels and fraud metadata are not valid prediction-time input features.

#### K. Interactive Visualizations

Ten interactive Plotly visualizations were successfully exported during the previous execution.

| Chart                                | Purpose                                                    |
| ------------------------------------ | ---------------------------------------------------------- |
| 01 — Fraud Class Distribution        | Visualizes legitimate and fraudulent transaction counts    |
| 02 — Fraud Scenario Distribution     | Compares injected fraud scenarios                          |
| 03 — Transaction Amount Distribution | Examines amount distribution and class differences         |
| 04 — Hourly Transaction Activity     | Shows transaction activity throughout the day              |
| 05 — Transaction Type by Fraud       | Compares transaction counts across fraud classes and types |
| 06 — Fraud Rate by Channel           | Compares fraud prevalence across payment channels          |
| 07 — Fraud Rate by Transaction Type  | Compares P2P and P2M fraud rates                           |
| 08 — Hourly Fraud Rate               | Shows hourly fraud prevalence                              |
| 09 — Amount Outlier Comparison       | Compares outlier percentages across fraud classes          |
| 10 — Fraud Rate by Status            | Compares fraud prevalence across transaction statuses      |
| 11 — Log Transaction Amount Distribution | Compares transaction amounts on a logarithmic x-axis     |
| 12 — Fraud Scenarios by Hour          | Shows injected fraud scenario counts by hour               |

Charts 06, 07, 08 and 10 include 95% Wilson intervals. Charts 04, 05 and 12 show counts, not normalized rates. The review covers all twelve charts; the earlier ten-chart count was outdated.

The phase acceptance checklist, findings and limitations are documented in [`docs/phase_03_eda.md`](docs/phase_03_eda.md). Field definitions, conditional null semantics and leakage boundaries are documented in [`docs/data_dictionary.md`](docs/data_dictionary.md).

#### L. Phase 03 Acceptance Summary

The final script audit and isolated end-to-end execution passed. It produced 25 CSV reports and 12 interactive HTML charts. All transaction-quality checks passed on the current 20,000-row synthetic dataset.

The EDA reports describe generated data only. Rate intervals quantify uncertainty within these simulated samples; they do not establish causality or real-world UPI fraud behavior. The numerical correlation analysis has one predictor (`amount`), so its scope limitation is recorded explicitly.

One legacy `hourly_fraud_comparison.csv` remains from an earlier implementation; the current script writes `hourly_fraud_analysis.csv` and does not use the legacy file.

**No machine-learning training has been initiated at this stage.**

---

## 8. Repository Structure

The repository follows a modular directory structure.

The following represents the intended organization, incorporating the currently established generation and analytics modules. Placeholder directories remain subject to implementation.

```text
UPI-Fraud-Intelligence-Platform/
│
├── README.md
├── LICENSE
├── .gitignore
├── .env.example
│
├── pyproject.toml
├── uv.lock
├── Makefile
├── docker-compose.yml
├── Dockerfile
│
├── configs/
│   ├── app.yaml
│   ├── database.yaml
│   ├── data_generation.yaml
│   ├── features.yaml
│   ├── model.yaml
│   ├── risk_rules.yaml
│   └── logging.yaml
│
├── data/
│   ├── raw/
│   │   └── generated/
│   │       ├── users.csv
│   │       ├── accounts.csv
│   │       ├── devices.csv
│   │       ├── merchants.csv
│   │       ├── beneficiaries.csv
│   │       ├── transactions_base.csv
│   │       └── transactions.csv
│   │
│   ├── interim/
│   ├── processed/
│   └── features/
│
├── reports/
│   └── phase_03/
│
├── docs/
│   ├── architecture/
│   ├── phases/
│   ├── data_generation/
│   ├── database/
│   ├── api/
│   ├── machine_learning/
│   ├── explainability/
│   ├── dashboard/
│   └── deployment/
│
├── notebooks/
│   ├── 01_data_generation_exploration.ipynb
│   ├── 02_data_quality_analysis.ipynb
│   ├── 03_eda.ipynb
│   ├── 04_feature_engineering.ipynb
│   └── 05_model_experiments.ipynb
│
├── scripts/
│
├── src/
│   └── upi_fraud/
│       │
│       ├── data_generation/
│       │   ├── generators/
│       │   │   ├── user_generator.py
│       │   │   ├── account_generator.py
│       │   │   ├── device_generator.py
│       │   │   ├── merchant_generator.py
│       │   │   ├── beneficiary_generator.py
│       │   │   ├── transaction_generator.py
│       │   │   └── generator.py
│       │   │
│       │   ├── validators/
│       │   │   └── entity_validator.py
│       │   │
│       │   ├── distributions/
│       │   ├── scenarios/
│       │   ├── exporters/
│       │   └── pipeline.py
│       │
│       ├── analytics/
│       │   └── exploratory_analysis.py
│       │
│       ├── database/
│       ├── ingestion/
│       ├── features/
│       ├── models/
│       ├── explainability/
│       ├── risk/
│       ├── api/
│       ├── investigation/
│       ├── dashboard/
│       └── monitoring/
│
├── tests/
│   ├── unit/
│   ├── integration/
│   └── validation/
│
└── deployment/
```

The tree is an architectural reference rather than a claim that every listed file or directory has already been created.

Generated data and analytical reports may be excluded from version control according to the repository's `.gitignore` and data-management policy.

---

## 9. Development Environment

The project uses Python 3.12 and uv for dependency and environment management.

### Prerequisites

- Python 3.12
- uv
- Git
- VS Code or another Python IDE

### Environment Setup

Clone the repository:

```bash
git clone https://github.com/Nikhil09052007/UPI-Fraud-Intelligence-Platform.git
```

Navigate into the project:

```bash
cd UPI-Fraud-Intelligence-Platform
```

Synchronize project dependencies:

```bash
uv sync
```

Activate the virtual environment in Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Run the synthetic data generation pipeline:

```powershell
uv run python -m src.upi_fraud.data_generation.generators.generator
```

Run the Phase 03 exploratory analysis:

```powershell
uv run python src/upi_fraud/analytics/exploratory_analysis.py
```

The project dependencies are managed through `pyproject.toml` and locked using `uv.lock`.

---

## 10. Engineering Principles

The project follows these development principles.

**1. Modularity**

Each component should have a clearly defined responsibility.

**2. Reproducibility**

Generation and experimentation should use controlled configurations and random seeds.

**3. Data Integrity**

Entities must satisfy structural constraints and valid relationships.

**4. Separation of Concerns**

Data generation, validation, persistence, analytics, feature engineering and model development should remain separate responsibilities.

**5. Configuration-Driven Development**

Parameters should be configurable rather than unnecessarily hardcoded.

**6. Explainability**

Fraud predictions should eventually provide interpretable information rather than functioning as unexplained classifications.

**7. Data Lineage and Auditability**

Original transactions, predictions, risk decisions and investigation actions should remain traceable.

**8. Leakage Prevention**

Only information available at the prediction time should be used to construct model input features.

**9. Reproducible Model Development**

Model training, evaluation, experiments and model versions should be traceable.

**10. Incremental Development**

Every component should be implemented, tested and documented before being treated as complete.

---

## 11. Documentation Strategy

Detailed documentation will be maintained alongside the implementation.

The documentation system will contain three levels.

### A. Project-Level Documentation

The root README explains:

- Overall platform objectives.
- System architecture.
- Technology stack.
- Development progress.
- Repository organization.
- Environment setup.
- Implementation status.

### B. Phase-Level Documentation

Each completed phase will receive a dedicated document explaining:

- Phase objectives.
- Problem being solved.
- Architecture and workflow.
- Components implemented.
- Technical decisions.
- Inputs and outputs.
- Validation and testing.
- Analytical findings, where applicable.
- Dependencies.
- Completion status.

### C. Module-Level Documentation

Individual Python modules will receive corresponding Markdown documentation.

For example:

```text
docs/
│
├── data_generation/
│   ├── overview.md
│   ├── configuration.md
│   ├── pipeline.md
│   ├── generators/
│   │   ├── user_generator.md
│   │   ├── account_generator.md
│   │   ├── device_generator.md
│   │   ├── merchant_generator.md
│   │   ├── beneficiary_generator.md
│   │   └── transaction_generator.md
│   └── validators/
│       └── entity_validator.md
│
└── phases/
    ├── phase_01_synthetic_data_generation.md
    ├── phase_02_fraud_injection.md
    └── phase_03_eda_data_quality.md
```

Each module document will explain its purpose, internal implementation, underlying concepts, dependencies, data relationships, execution and validation.

Documentation will be updated as development progresses.

---

## 12. Future Development Roadmap

After the current EDA and data-quality work is approved, the remaining development roadmap is:

### Phase 04 — PostgreSQL Database Design and Integration

- Design normalized relational schemas.
- Define primary keys, foreign keys and constraints.
- Establish SQLAlchemy models.
- Implement Alembic migrations.
- Load and reconcile the generated datasets.
- Establish PostgreSQL as the operational system of record.

### Phase 05 — SQL Analytics and Behavioural Analysis

- Develop analytical SQL queries.
- Implement aggregations and window functions.
- Investigate transaction velocity and behavioural patterns.
- Compare SQL results with Python-based analysis.

### Phase 06 — Feature Engineering and ML Dataset Construction

- Develop transaction-level features.
- Engineer historical user, device and beneficiary features.
- Construct time-aware behavioural features.
- Perform feature availability and leakage audits.
- Establish a reproducible model-ready dataset.

### Phase 07 — Machine Learning Development and Evaluation

- Establish baseline models.
- Train suitable classification algorithms.
- Investigate class imbalance.
- Evaluate precision, recall, F1-score, ROC-AUC and PR-AUC.
- Perform threshold analysis and model calibration.
- Investigate model performance across fraud scenarios.

### Phase 08 — Explainable AI

- Integrate SHAP.
- Investigate global and local feature contributions.
- Develop interpretable prediction explanations.
- Evaluate explanation consistency.

### Phase 09 — Risk Intelligence and Scoring

- Develop risk scoring mechanisms.
- Implement configurable risk rules.
- Establish risk categories and reason codes.
- Design decision workflows such as allow, monitor, review and block.
- Separate risk decisions from original transaction records.

### Phase 10 — FastAPI Transaction Processing and Prediction Service

- Develop transaction intake endpoints.
- Implement request validation.
- Integrate PostgreSQL.
- Integrate the trained model.
- Persist predictions separately.
- Implement error handling, logging and API testing.

### Phase 11 — Fraud Investigation System

- Develop transaction investigation workflows.
- Support suspicious transaction review.
- Record investigation actions.
- Maintain feedback and audit history.

### Phase 12 — Streamlit Dashboard

- Develop operational metrics and visualizations.
- Implement transaction filtering and investigation views.
- Display model predictions and risk explanations.
- Integrate Plotly visualizations.
- Connect the dashboard to the operational data layer.

### Phase 13 — Monitoring, Feedback and Model Lifecycle

- Monitor data quality.
- Monitor model performance.
- Investigate feature and prediction drift.
- Establish feedback mechanisms.
- Integrate MLflow for experiment tracking and model management.

### Phase 14 — Automated Testing and Quality Assurance

- Develop unit tests.
- Develop integration tests.
- Test API and database workflows.
- Validate data contracts.
- Test feature consistency and reproducibility.

### Phase 15 — Docker, Deployment and Final Integration

- Containerize application components.
- Configure environment variables and secrets.
- Implement service health checks.
- Deploy the integrated application.
- Finalize architecture documentation.
- Prepare the project demonstration and portfolio presentation.

---

## 13. Project Vision

The ultimate objective is to build more than a fraud classification model.

The platform is intended to demonstrate how multiple engineering and data science disciplines can work together to develop an intelligent financial fraud monitoring system.

It combines:

- Data engineering and synthetic data simulation.
- Relational database design and SQL.
- Statistical analysis and feature engineering.
- Machine learning and predictive modelling.
- Explainable AI.
- Backend engineering and API development.
- Risk intelligence and investigation.
- Interactive data visualization.
- Software testing and deployment.
- Monitoring and model lifecycle management.

The final system should demonstrate an end-to-end understanding of how data moves from generation and storage to prediction, interpretation, investigation and operational intelligence.

---

## Repository

GitHub: [UPI-Fraud-Intelligence-Platform](https://github.com/Nikhil09052007/UPI-Fraud-Intelligence-Platform)

**Project Status:** Active Development

**Current Development Phase:** Phase 04 — PostgreSQL Database Design and Integration

**Last Documentation Update:** 29 December 2026

**Note:** This README is a living document. Implementation status, architecture, technical documentation and development progress will be updated as new components are implemented and validated.

