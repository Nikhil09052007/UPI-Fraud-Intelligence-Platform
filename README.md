# UPI Fraud Intelligence Platform

### An End-to-End Intelligent System for UPI Transaction Monitoring, Fraud Detection, Risk Assessment and Investigation

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12-blue?logo=python" />
  <img src="https://img.shields.io/badge/Status-Active%20Development-orange" />
  <img src="https://img.shields.io/badge/Architecture-Modular%20Monolith-purple" />
  <img src="https://img.shields.io/badge/Data-Synthetic-lightgrey" />
  <img src="https://img.shields.io/badge/Phase%2002-Completed-brightgreen" />
</p>

---

## 1. Project Overview

The **UPI Fraud Intelligence Platform** is an end-to-end data engineering, machine learning and fraud intelligence project designed to simulate how a modern digital payment ecosystem can monitor transactions, identify suspicious behaviour, evaluate fraud risks and support investigation.

The project aims to go beyond conventional fraud detection models that simply classify transactions as fraudulent or legitimate.

Instead, it focuses on developing a complete operational workflow that connects synthetic data generation, data validation, database management, transaction processing, machine learning, explainable AI, risk intelligence and interactive monitoring.

The system simulates a UPI-like ecosystem containing:

- Users.
- Bank accounts.
- Devices.
- Merchants.
- Beneficiaries.
- Financial transactions.

Using this simulated environment, the platform will progressively develop the capabilities required to identify suspicious transaction patterns and provide meaningful information to support fraud investigation.

**Data disclaimer:** All currently generated records are synthetic. They do not represent actual UPI transactions, bank customers or financial institutions. The configured fraud ratio and fraud scenarios are controlled simulation parameters, not estimates of real-world fraud prevalence.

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

1. Build a synthetic UPI ecosystem.
2. Generate interconnected entities and transaction records.
3. Establish reliable data validation mechanisms.
4. Develop a structured data ingestion pipeline.
5. Store operational transaction data in PostgreSQL.
6. Perform exploratory data analysis and behavioural analysis.
7. Engineer meaningful fraud detection features.
8. Develop and evaluate machine learning models.
9. Implement explainable AI for model interpretability.
10. Develop transaction-level risk scoring.
11. Build APIs for transaction processing and fraud prediction.
12. Develop an investigation-oriented dashboard.
13. Monitor model performance and data quality.
14. Containerize and deploy the application.

## 4. System Architecture

The project follows a **Modular Monolith Architecture**.

Different functional components are organized into separate modules while remaining part of a unified application.

The architecture is designed to maintain separation of responsibilities and make individual components easier to develop, test and maintain.

### 4.1 Intended End-to-End System Workflow

The following diagram represents the overall planned platform architecture. Components beyond the current data-generation stage are not yet operational.

```mermaid
flowchart TD
    A["UPI Fraud Intelligence Platform"] --> B["Synthetic Data Generation"]
    B --> C["Entity Generation"]
    C --> D["Transaction Generation"]
    D --> E["Data Validation"]
    E --> F["Fraud Scenario Injection"]
    F --> G["Post-Injection Validation"]
    G --> H["CSV Export"]
    H --> I["Data Ingestion"]
    I --> J[("PostgreSQL")]
    J --> K["SQL Analytics"]
    J --> L["Data Processing"]
    K --> M["Feature Engineering"]
    L --> M
    M --> N["Machine Learning"]
    N --> O["Fraud Prediction"]
    O --> P["Risk Intelligence"]
    P --> Q["Explainable AI"]
    P --> R["Risk Scoring"]
    Q --> S["Investigation System"]
    R --> S
    S --> T["Streamlit Dashboard"]
    T --> U["Monitoring and Alerts"]

    style B fill:#d1fae5,stroke:#059669,color:#111827
    style C fill:#d1fae5,stroke:#059669,color:#111827
    style D fill:#d1fae5,stroke:#059669,color:#111827
    style E fill:#d1fae5,stroke:#059669,color:#111827
    style F fill:#d1fae5,stroke:#059669,color:#111827
    style G fill:#d1fae5,stroke:#059669,color:#111827
    style H fill:#d1fae5,stroke:#059669,color:#111827
```

Green components represent the completed data-generation and export workflow. The remaining components represent the intended development roadmap.

### 4.2 Current Implemented Data Pipeline

```mermaid
flowchart TD
    A["configs/data_generation.yaml"] --> B["Master Generation Pipeline"]
    B --> C["Generate Users"]
    B --> D["Generate Accounts"]
    B --> E["Generate Devices"]
    B --> F["Generate Merchants"]
    B --> G["Generate Beneficiaries"]
    C --> H["Generate Transactions"]
    D --> H
    E --> H
    F --> H
    G --> H
    H --> I["Validate Base Transactions"]
    I --> J["High-Velocity Fraud"]
    J --> K["Unusual-Amount Fraud"]
    K --> L["Unusual-Device Fraud"]
    L --> M["Unusual-Timing Fraud"]
    M --> N["Suspicious-Beneficiary Fraud"]
    N --> O["Revalidate Transactions"]
    O --> P["Export CSV Datasets"]
    P --> Q["Generation Metadata"]

    style A fill:#dbeafe,stroke:#2563eb,color:#111827
    style I fill:#d1fae5,stroke:#059669,color:#111827
    style O fill:#d1fae5,stroke:#059669,color:#111827
    style P fill:#d1fae5,stroke:#059669,color:#111827
    style Q fill:#d1fae5,stroke:#059669,color:#111827
```

## 5. Technology Stack

The project is designed around the following technologies.

| Technology | Responsibility |
|---|---|
| Python 3.12 | Primary programming language |
| uv | Dependency and environment management |
| NumPy | Numerical operations and random generation |
| Pandas | Structured data manipulation |
| PyYAML | Configuration management |
| Faker | Synthetic data generation |
| PostgreSQL | Primary operational database |
| SQLAlchemy | Database ORM |
| Alembic | Database migrations |
| FastAPI | Backend API development |
| Scikit-learn | Machine learning |
| XGBoost | Gradient boosting |
| LightGBM | Gradient boosting |
| SHAP | Explainable AI |
| Streamlit | Interactive dashboard |
| Plotly | Data visualization |
| MLflow | Experiment tracking and model management |
| Pytest | Automated testing |
| Docker | Containerization and deployment |

The technologies listed above represent the intended stack. Their implementation will be documented as each component is developed.

## 6. Project Development Progress

Development is organized into multiple phases.

Each phase will be considered complete only after its implementation and relevant validation have been completed. Documentation will continue to evolve alongside implementation.

| Phase | Description | Status |
|---|---|---|
| 01 | Foundation and Synthetic Data Generation | Completed |
| 02 | Fraud Injection and Data Validation | Completed |
| 03 | EDA and Data Quality | Completed |
| 04 | PostgreSQL Database Engineering | Planned |
| 05 | SQL Analytics | Planned |
| 06 | Feature Engineering | Planned |
| 07 | Machine Learning | Planned |
| 08 | Explainable AI | Planned |
| 09 | Risk Scoring and Decision Engine | Planned |
| 10 | FastAPI Backend | Planned |
| 11 | Streamlit Investigation Dashboard | Planned |
| 12 | Testing and Quality Engineering | Planned |
| 13 | MLOps and Monitoring | Planned |
| 14 | Docker and Deployment | Planned |
| 15 | Integration and Portfolio Readiness | Planned |

---

## 7. Current Implementation: Synthetic Data Generation

**Current milestone: Synthetic data generation, fraud scenario injection, validation and export completed.**

The first major implementation stage builds a synthetic UPI ecosystem.

Before generating transactions, the project establishes the entities that participate in the simulated payment environment and defines their relationships.

For example:

- A user owns one or more bank accounts.
- A user can register multiple devices.
- A merchant can receive payments.
- A user can transfer money to different beneficiaries.
- Transactions connect these entities.

This entity-based approach generates interconnected records rather than unrelated random datasets.

### 7.1 Configuration-Driven Generation

The generation process uses:

`configs/data_generation.yaml`

This file centralizes generation parameters such as:

- Random seed.
- Target entity counts.
- Development environment settings.
- Entity-specific generation parameters.
- Transaction generation targets.
- Fraud ratio targets.
- Fraud scenario configurations.
- Validation settings.
- Export settings.

The generation pipeline uses NumPy's random number generation functionality with a configured seed of `42`.

Example:

```python
import numpy as np

rng = np.random.default_rng(42)
```

The same seed and generation configuration allow reproducibility, provided that the generation operations and their order remain consistent.

### 7.2 Generated Dataset Summary

The following datasets were successfully generated, validated and exported.

| Entity | Generated Records |
|---|---:|
| Users | 5,000 |
| Bank Accounts | 6,000 |
| Devices | 7,000 |
| Merchants | 300 |
| Beneficiaries | 10,000 |
| Base Transactions | 20,000 |
| Final Transactions | 20,000 |

**Total transaction records:** 20,000.

**Configured fraud target:** 5%.

### 7.3 Implemented Entity Generators

All six generation components below have been executed successfully through the master generation pipeline.

#### A. User Generator

File:

`src/upi_fraud/data_generation/generators/user_generator.py`

Purpose:

Generates synthetic user records for the simulated payment ecosystem.

Generated attributes include:

- `user_id`
- `age`
- `city`
- `state`
- `registration_date`

**Generated records:** 5,000.

#### B. Account Generator

File:

`src/upi_fraud/data_generation/generators/account_generator.py`

Purpose:

Generates synthetic bank account records associated with previously generated users.

Important characteristics:

- Each account has a unique identifier.
- Every account references an existing user.
- A user can own between one and three accounts.
- Account generation depends on the previously generated user dataset.

**Generated records:** 6,000.

#### C. Device Generator

File:

`src/upi_fraud/data_generation/generators/device_generator.py`

Purpose:

Generates device records associated with users.

Device information supports transaction-level behavioural analysis and the identification of unfamiliar devices.

Generated attributes include device identifiers, user relationships, operating systems, device models, device status and registration dates.

**Generated records:** 7,000.

#### D. Merchant Generator

File:

`src/upi_fraud/data_generation/generators/merchant_generator.py`

Purpose:

Represents merchants participating in the simulated UPI environment.

Merchant records provide a foundation for merchant-level transaction analysis and suspicious payment behaviour.

**Generated records:** 300.

#### E. Beneficiary Generator

File:

`src/upi_fraud/data_generation/generators/beneficiary_generator.py`

Purpose:

Represents recipients of transactions.

Beneficiary relationships help simulate payment networks and support the identification of suspicious transfer patterns.

**Generated records:** 10,000.

#### F. Transaction Generator

File:

`src/upi_fraud/data_generation/generators/transaction_generator.py`

Purpose:

Generates transaction records connecting previously generated entities.

Transaction attributes include:

- `transaction_id`
- `sender_user_id`
- `sender_account_id`
- `receiver_account_id`
- `beneficiary_id`
- `merchant_id`
- `device_id`
- `transaction_type`
- `amount`
- `timestamp`
- `payment_channel`
- `transaction_status`

**Generated records:** 20,000.

### 7.4 Transaction Generation Characteristics

The transaction generator uses configuration-driven parameters.

| Parameter | Configuration |
|---|---|
| Total transactions | 20,000 |
| Transaction date start | 2026-01-01 |
| Transaction date end | 2026-12-22 |
| P2P transaction share | 70% |
| P2M transaction share | 30% |
| Minimum amount | ₹1 |
| Maximum amount | ₹100,000 |
| Amount distribution | Lognormal |
| Successful transactions | 95% |
| Failed transactions | 4% |
| Pending transactions | 1% |
| Random seed | 42 |

Payment channels:

- `UPI_ID`
- `QR_CODE`
- `MOBILE_NUMBER`

The generated transaction records reference the simulated ecosystem's users, accounts, devices, merchants and beneficiaries.

Some transaction fields are conditionally empty depending on transaction type. For example, merchant-related fields are not expected to be populated for every P2P transaction.

### 7.5 Data Validation

File:

`src/upi_fraud/data_generation/validators/entity_validator.py`

Data validation is an essential part of the generation process.

Generating records is not sufficient. The generated entities must also satisfy structural and logical constraints.

Implemented validation functions include:

- `validate_users()`
- `validate_accounts()`
- `validate_devices()`
- `validate_merchants()`
- `validate_beneficiaries()`
- `validate_transactions()`

The validation workflow checks relevant constraints, including:

- Required fields.
- Missing values.
- Unique identifiers.
- Expected record counts.
- Allowed attribute values.
- Referential integrity.
- Entity relationships.
- Transaction timestamp validity.
- Transaction amount validity.
- Transaction type consistency.
- Fraud label and transaction integrity after injection.

For example, account validation checks whether account records reference valid users. Transaction validation checks relationships between transaction records and their corresponding entities.

This prevents invalid or orphaned records from entering subsequent stages of the system.

### 7.6 Master Generation Pipeline

File:

`src/upi_fraud/data_generation/generators/generator.py`

The master generation pipeline coordinates the complete generation workflow.

Its responsibilities include:

1. Loading the YAML configuration.
2. Initializing reproducible random generation.
3. Generating users.
4. Generating accounts.
5. Generating devices.
6. Generating merchants.
7. Generating beneficiaries.
8. Generating transactions.
9. Validating generated datasets.
10. Injecting configured fraud scenarios.
11. Revalidating final transactions.
12. Exporting datasets.
13. Saving generation metadata.

Execution command:

```powershell
uv run python -m src.upi_fraud.data_generation.generators.generator
```

The pipeline completed successfully with all six entity and transaction validation stages passing.

### 7.7 Fraud Scenario Injection

File:

`src/upi_fraud/data_generation/generators/fraud_scenario_injector.py`

After generating and validating the base transactions, the pipeline introduces controlled fraudulent behaviour through five configured scenarios.

The target fraud ratio is 5% of 20,000 transactions:

\[
20,000 \times 0.05 = 1,000
\]

The fraud scenarios are designed to be mutually exclusive during injection. Each scenario selects transactions that have not already been labelled as fraudulent.

#### Scenario 1: High-Velocity Fraud

**Target:** 300 transactions.

Simulates rapid successive transactions from the same sender within a short period.

Configuration:

- Scenario weight: 30%.
- Transactions per burst: 4.
- Time window: 5 minutes.
- Selected users: 75.

Implementation changes transaction timestamps to create concentrated transaction bursts.

Execution result:

| Metric | Result |
|---|---:|
| Target transactions | 300 |
| Injected transactions | 300 |
| Selected users | 75 |
| Transactions per burst | 4 |
| Time window | 5 minutes |

<badge color="success">Injection successful</badge>

#### Scenario 2: Unusual-Amount Fraud

**Target:** 250 transactions.

Simulates transactions whose amounts are unusually high relative to the sender's historical transaction behaviour.

The injection logic uses sender-specific transaction history, median-based baselines and a Median Absolute Deviation (MAD)-based threshold.

Configuration:

- Scenario weight: 25%.
- Minimum history transactions: 3.
- Amount multiplier: 5.0.
- MAD multiplier: 6.0.
- Maximum transaction amount: ₹100,000.

The threshold is a controlled simulation heuristic, not a statistically calibrated real-world fraud threshold.

Execution result:

| Metric | Result |
|---|---:|
| Target transactions | 250 |
| Injected transactions | 250 |
| Selected users | 250 |
| Amount multiplier | 5.0 |
| MAD multiplier | 6.0 |

<badge color="success">Injection successful</badge>

#### Scenario 3: Unusual-Device Fraud

**Target:** 200 transactions.

Simulates a transaction originating from a device that the sender has not previously used.

The injection logic selects another device associated with the same user, subject to the device's registration date and transaction history.

This preserves device ownership consistency while introducing unfamiliar-device behaviour.

Execution result:

| Metric | Result |
|---|---:|
| Target transactions | 200 |
| Injected transactions | 200 |
| Selected users | 200 |
| Device ownership validation | Passed |

<badge color="success">Injection successful</badge>

#### Scenario 4: Unusual-Timing Fraud

**Target:** 150 transactions.

Simulates transactions occurring during unusual hours relative to the configured preferred transaction period.

Configuration:

- Scenario weight: 15%.
- Preferred hours: 07:00–22:59.
- Unusual hours: 00:00–05:59.
- Minimum history transactions: 2.

The injection logic modifies transaction timestamps while preserving their original calendar dates.

Execution result:

| Metric | Result |
|---|---:|
| Target transactions | 150 |
| Injected transactions | 150 |
| Selected users | 150 |
| Transaction dates preserved | Yes |

<badge color="success">Injection successful</badge>

#### Scenario 5: Suspicious-Beneficiary Fraud

**Target:** 100 transactions.

Simulates transfers involving beneficiaries whose status is not `ACTIVE`.

The injection logic selects a non-active beneficiary associated with the sender and updates both:

- `beneficiary_id`
- `receiver_account_id`

The beneficiary ownership and receiver-account relationship are checked after injection.

Execution result:

| Metric | Result |
|---|---:|
| Target transactions | 100 |
| Injected transactions | 100 |
| Selected users | 100 |
| INACTIVE beneficiaries | 78 |
| BLOCKED beneficiaries | 22 |
| Beneficiary ownership | Valid |
| Receiver-account relationship | Valid |

<badge color="success">Injection successful</badge>

### 7.8 Final Fraud Distribution

The completed fraud injection pipeline produced the following distribution.

```mermaid
pie showData
    title Fraud Scenario Distribution (1,000 Fraud Transactions)
    "High Velocity - 300" : 300
    "Unusual Amount - 250" : 250
    "Unusual Device - 200" : 200
    "Unusual Timing - 150" : 150
    "Suspicious Beneficiary - 100" : 100
```

| Fraud Scenario | Transactions | Share of Fraud |
|---|---:|---:|
| High velocity | 300 | 30% |
| Unusual amount | 250 | 25% |
| Unusual device | 200 | 20% |
| Unusual timing | 150 | 15% |
| Suspicious beneficiary | 100 | 10% |
| **Total** | **1,000** | **100%** |

Each scenario's contribution to the complete 20,000-transaction dataset is:

| Fraud Scenario | Share of All Transactions |
|---|---:|
| High velocity | 1.50% |
| Unusual amount | 1.25% |
| Unusual device | 1.00% |
| Unusual timing | 0.75% |
| Suspicious beneficiary | 0.50% |
| **Total fraud** | **5.00%** |

### 7.9 Final Class Distribution

The final dataset contains 19,000 legitimate-labelled transactions and 1,000 fraud-labelled transactions.

```mermaid
pie showData
    title Final Transaction Class Distribution
    "Legitimate - 19,000 (95%)" : 19000
    "Fraud - 1,000 (5%)" : 1000
```

| Class | Label | Transactions | Percentage |
|---|---:|---:|---:|
| Legitimate | 0 | 19,000 | 95% |
| Fraud | 1 | 1,000 | 5% |
| **Total** | | **20,000** | **100%** |

This creates a controlled class-imbalanced classification dataset. Later model evaluation must account for the imbalance instead of relying on accuracy alone.

### 7.10 Ground-Truth Fraud Labels

The final transaction dataset contains three additional columns:

| Column | Purpose |
|---|---|
| `is_fraud` | Binary fraud target: 0 or 1 |
| `fraud_scenario` | Identifies the injected fraud scenario |
| `fraud_reason` | Records the reason associated with the injected fraud |

These columns provide ground-truth annotations for supervised machine learning.

**Important data-leakage rule:** These three columns must not be used as model input features.

- `is_fraud` is the prediction target.
- `fraud_scenario` is a scenario annotation.
- `fraud_reason` is an explanatory annotation.

The scenario and reason columns can be used for post-prediction analysis and evaluation, but not as predictors of the target.

### 7.11 Post-Injection Validation Results

After all five scenarios were injected, the transaction dataset was validated again.

The following results were confirmed through the execution and verification commands.

| Validation Check | Observed Result |
|---|---|
| Total transaction records | 20,000 |
| Fraud transactions | 1,000 |
| Legitimate transactions | 19,000 |
| Fraud ratio | 5% |
| Duplicate transaction IDs | 0 |
| Missing fraud labels | 0 |
| Transaction validation | Passed |
| Beneficiary ownership | Valid |
| Receiver-account relationship | Valid |
| Suspicious beneficiary statuses | Non-active |

The final scenario counts were independently checked from `transactions.csv` and matched the configured targets exactly.

### 7.12 Data Export and Storage

The master pipeline successfully exports the generated datasets to:

`data/raw/generated/`

Current exported files:

```text
data/
└── raw/
    └── generated/
        ├── users.csv
        ├── accounts.csv
        ├── devices.csv
        ├── merchants.csv
        ├── beneficiaries.csv
        ├── transactions_base.csv
        ├── transactions.csv
        └── generation_metadata.json
```

The two transaction datasets have different purposes.

**`transactions_base.csv`**

Contains the original 20,000 generated transactions before fraud injection.

**`transactions.csv`**

Contains the final 20,000 transactions after fraud injection, including the ground-truth fraud labels and scenario annotations.

**`generation_metadata.json`**

Records generation information, dataset summaries and fraud injection metadata, including scenario-level execution details.

The current export format is CSV. PostgreSQL ingestion and persistent database storage have not yet been implemented.

### 7.13 Data Generation Completion Summary

The complete data-generation and fraud-injection workflow has been executed successfully.

| Component | Status |
|---|---|
| Configuration loading | Completed |
| User generation | Completed |
| Account generation | Completed |
| Device generation | Completed |
| Merchant generation | Completed |
| Beneficiary generation | Completed |
| Transaction generation | Completed |
| Entity validation | Passed |
| Transaction validation | Passed |
| High-velocity fraud injection | Passed |
| Unusual-amount fraud injection | Passed |
| Unusual-device fraud injection | Passed |
| Unusual-timing fraud injection | Passed |
| Suspicious-beneficiary fraud injection | Passed |
| Post-injection validation | Passed |
| CSV export | Completed |
| Generation metadata export | Completed |

**Phase 02 is completed at the generation, validation and export checkpoint.**

This does not mean that exploratory data analysis, statistical realism assessment or feature engineering has been completed. Those activities remain part of subsequent development.

---

## 8. Repository Structure

The project follows a modular directory structure.

The structure below distinguishes the currently implemented data-generation modules from directories reserved for future development.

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
│   └── data_generation.yaml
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
│   │       ├── transactions.csv
│   │       └── generation_metadata.json
│   │
│   ├── interim/
│   ├── processed/
│   ├── features/
│   └── external/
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
│       │   │   ├── fraud_scenario_injector.py
│       │   │   └── generator.py
│       │   │
│       │   └── validators/
│       │       └── entity_validator.py
│       │
│       ├── database/
│       ├── ingestion/
│       ├── analytics/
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

**Repository structure note:** The data-generation modules and exported datasets listed above reflect the completed implementation checkpoint. Other directories and notebooks represent the planned project organization and should not be interpreted as completed functionality merely because they appear in the intended structure.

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

The project dependencies are managed through `pyproject.toml` and locked using `uv.lock`.

### Run the Data Generation Pipeline

From the project root:

```powershell
uv run python -m src.upi_fraud.data_generation.generators.generator
```

The pipeline generates, validates and exports the synthetic datasets.

### Verify the Final Transaction Dataset

```powershell
uv run python -c "import pandas as pd; df=pd.read_csv('data/raw/generated/transactions.csv'); print(df.shape); print(df['is_fraud'].value_counts()); print(df['fraud_scenario'].value_counts()); print('Duplicate IDs:',df['transaction_id'].duplicated().sum())"
```

Expected high-level results:

```text
(20000, 15)

is_fraud
0    19000
1     1000

fraud_scenario
high_velocity             300
unusual_amount            250
unusual_device            200
unusual_timing            150
suspicious_beneficiary    100
```

---

## 10. Engineering Principles

The project follows these development principles:

**1. Modularity**

Each component should have a clearly defined responsibility.

**2. Reproducibility**

Generation and experimentation should use controlled configurations and random seeds.

**3. Data Integrity**

Entities must satisfy structural constraints and valid relationships.

**4. Separation of Concerns**

Data generation, validation, persistence, analytics and model development should remain separate responsibilities.

**5. Configuration-Driven Development**

Parameters should be configurable rather than unnecessarily hardcoded.

**6. Explainability**

Fraud predictions should eventually provide interpretable information rather than functioning as unexplained classifications.

**7. Incremental Development**

Every component should be implemented, tested and documented before being treated as complete.

**8. Data Leakage Prevention**

Ground-truth labels and post-event annotations must remain separate from model input features.

**9. Reproducible Experimentation**

Model experiments should use documented datasets, configurations, evaluation procedures and random seeds.

---

## 11. Documentation Strategy

Detailed documentation will be maintained alongside the implementation.

The documentation system will contain three levels.

### A. Project-Level Documentation

The root README explains the overall platform, architecture, development progress, current implementation and setup.

### B. Phase-Level Documentation

Each completed phase will receive a dedicated document explaining:

- Phase objectives.
- Problem being solved.
- Architecture and workflow.
- Components implemented.
- Technical decisions.
- Inputs and outputs.
- Validation and testing.
- Dependencies.
- Completion status.

### C. Module-Level Documentation

Individual Python modules will receive corresponding Markdown documentation.

For example:

```text
docs/
└── data_generation/
    ├── overview.md
    ├── configuration.md
    ├── pipeline.md
    ├── fraud_scenario_injection.md
    │
    ├── generators/
    │   ├── user_generator.md
    │   ├── account_generator.md
    │   ├── device_generator.md
    │   ├── merchant_generator.md
    │   ├── beneficiary_generator.md
    │   ├── transaction_generator.md
    │   └── fraud_scenario_injector.md
    │
    └── validators/
        └── entity_validator.md
```

Each module document will explain its purpose, internal implementation, underlying concepts, dependencies, data relationships, execution and validation.

Documentation will be updated as development progresses.

---

## 12. Future Development

The next development milestones are:

1. Perform comprehensive exploratory data analysis and data quality assessment.
2. Analyze normal and fraudulent transaction behaviour.
3. Review the realism and statistical properties of the injected fraud scenarios.
4. Establish a clean analytical dataset and document feature/label boundaries.
5. Develop the data ingestion pipeline.
6. Establish PostgreSQL database models and relationships.
7. Build SQL-based analytical workflows.
8. Develop behavioural and transaction-level features.
9. Train and evaluate fraud detection models.
10. Integrate SHAP-based explainability.
11. Develop risk scoring and intelligence mechanisms.
12. Build FastAPI endpoints.
13. Implement fraud investigation workflows.
14. Develop an interactive Streamlit dashboard.
15. Introduce automated testing and monitoring.
16. Containerize and deploy the application.
17. Complete system integration and technical documentation.

### Completed Milestone: Exploratory Data Analysis

Phase 03 profiles the generated datasets, investigates conditional missingness, checks transaction quality, compares synthetic fraud behavior, and exports interactive visualizations. The detailed findings and acceptance criteria are recorded in [`docs/phase_03_eda.md`](docs/phase_03_eda.md), with field meanings and leakage boundaries in [`docs/data_dictionary.md`](docs/data_dictionary.md).

The current dataset contains 20,000 transactions: 19,000 legitimate and 1,000 injected fraud records. All findings are synthetic and should not be presented as real-world UPI behavior. The EDA script was validated end-to-end with output redirected to a temporary directory so existing report changes were preserved.

The next phase is PostgreSQL database engineering, followed by SQL analytics.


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

The final system should demonstrate an end-to-end understanding of how data moves from generation and storage to prediction, interpretation and operational intelligence.

---

## Repository

GitHub: [UPI Fraud Intelligence Platform](https://github.com/Nikhil09052007/UPI-Fraud-Intelligence-Platform)

**Project Status:** Active Development

**Current Checkpoint:** Phase 02 — Synthetic Data Generation and Fraud Injection Completed

**Last Documentation Update:** 24 December 2026

**Note:** This README is a living document. Implementation status, architecture, technical documentation and development progress will be updated as new components are completed and validated.
