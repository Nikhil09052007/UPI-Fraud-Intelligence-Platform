# UPI Fraud Intelligence Platform

### An End-to-End Intelligent System for UPI Transaction Monitoring, Fraud Detection, Risk Assessment and Investigation

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12-blue?logo=python" />
  <img src="https://img.shields.io/badge/Status-In%20Development-orange" />
  <img src="https://img.shields.io/badge/Architecture-Modular%20Monolith-purple" />
  <img src="https://img.shields.io/badge/Data-Synthetic-lightgrey" />
</p>

---

## 1. Project Overview

The **UPI Fraud Intelligence Platform** is an end-to-end data engineering, machine learning and fraud intelligence project designed to simulate how a modern digital payment ecosystem can monitor transactions, identify suspicious behaviour, evaluate fraud risks and support investigation.

The project aims to go beyond conventional fraud detection models that simply classify transactions as fraudulent or legitimate.

Instead, it focuses on developing a complete operational workflow that connects synthetic data generation, data validation, database management, transaction processing, machine learning, explainable AI, risk intelligence and interactive monitoring.

The system simulates a UPI-like ecosystem containing users, bank accounts, devices, merchants, beneficiaries and financial transactions.

Using this simulated environment, we will develop an intelligent platform capable of identifying suspicious transaction patterns and providing meaningful information to support fraud investigation.

**Important:** All initially generated records are synthetic. They do not represent actual UPI transactions, bank customers or financial institutions. The project is an independent simulation and is not connected to actual UPI infrastructure, banks or NPCI.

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
3. Establish reliable data validation mechanisms.
4. Simulate realistic fraudulent transaction behaviour.
5. Develop a structured data ingestion pipeline.
6. Store operational transaction data in PostgreSQL.
7. Perform exploratory data analysis and behavioural analysis.
8. Engineer meaningful fraud detection features.
9. Develop and evaluate machine learning models.
10. Implement explainable AI for model interpretability.
11. Develop transaction-level risk scoring.
12. Build APIs for transaction processing and fraud prediction.
13. Develop an investigation-oriented dashboard.
14. Monitor model performance and data quality.
15. Containerize and deploy the application.

## 4. System Architecture

The project follows a **Modular Monolith Architecture**.

Different functional components are organized into separate modules while remaining part of a unified application.

The architecture is designed to maintain separation of responsibilities and make individual components easier to develop, test and maintain.

### High-Level System Workflow

```text
                  UPI FRAUD INTELLIGENCE PLATFORM
                              |
                              v
                 SYNTHETIC DATA GENERATION
                              |
           +------------------+------------------+
           |                  |                  |
          Users             Accounts           Devices
           |                  |                  |
           +------------------+------------------+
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
                     DATA INGESTION
                              |
                              v
                        POSTGRESQL
                              |
                +-------------+-------------+
                |                           |
                v                           v
          SQL ANALYTICS              DATA PROCESSING
                |                           |
                +-------------+-------------+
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
                    RISK INTELLIGENCE
                              |
                     +--------+--------+
                     |                 |
                     v                 v
                EXPLAINABLE AI    RISK SCORING
                     |                 |
                     +--------+--------+
                              |
                              v
                    INVESTIGATION SYSTEM
                              |
                              v
                    STREAMLIT DASHBOARD
                              |
                              v
                     MONITORING & ALERTS
```

*This represents the intended end-to-end architecture. The components beyond the currently completed synthetic entity and transaction generation stages remain under development or are planned.*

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

The technologies listed above represent the project's intended stack. Their implementation will be documented as each component is developed.

## 6. Project Development Progress

Development is organized into multiple phases.

Each phase will be considered complete only after its implementation, testing and corresponding technical documentation are finished.

| Phase | Description | Status |
|---|---|---|
| 01 | Project Foundation and Environment Setup | Completed |
| 02 | Synthetic Data Generation | In Progress |
| 03 | Data Ingestion Pipeline | Planned |
| 04 | PostgreSQL Database Integration | Planned |
| 05 | Exploratory Data Analysis and SQL Analytics | Planned |
| 06 | Feature Engineering | Planned |
| 07 | Machine Learning Development | Planned |
| 08 | Explainable AI | Planned |
| 09 | Risk Intelligence and Scoring | Planned |
| 10 | FastAPI Development | Planned |
| 11 | Fraud Investigation System | Planned |
| 12 | Streamlit Dashboard | Planned |
| 13 | Testing and Monitoring | Planned |
| 14 | Docker and Deployment | Planned |
| 15 | Final Integration and Documentation | Planned |

---

## 7. Current Implementation: Synthetic Data Generation

**Current development focus: Synthetic ecosystem generation and preparation for fraud simulation.**

The first major implementation stage is building a synthetic UPI ecosystem.

Before generating transactions, we need to establish the entities that participate in the payment environment and define their relationships.

For example:

- A user owns one or more bank accounts.
- A user can register multiple devices.
- A merchant can receive payments.
- A user can transfer money to different beneficiaries.
- Transactions connect these entities.

This entity-based approach helps generate interconnected records rather than unrelated random datasets.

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
- Fraud scenario configuration.

Current configured targets:

| Entity | Configured Target |
|---|---:|
| Users | 5,000 |
| Bank Accounts | 6,000 |
| Devices | 7,000 |
| Merchants | 300 |
| Beneficiaries | 10,000 |
| Transactions | 20,000 |
| Target Fraud Ratio | 5% |

These values represent the configured generation targets. The generated datasets have been successfully exported using the current configuration.

### 7.2 Implemented Components

The following generators have been implemented.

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

The generator uses configuration-driven parameters and controlled randomness.

**Configured target:** 5,000 users.

**Status:** Implemented and validated.

#### B. Account Generator

File:

`src/upi_fraud/data_generation/generators/account_generator.py`

Purpose:

Generates synthetic bank account records associated with previously generated users.

The generator establishes a one-to-many relationship between users and accounts.

Important characteristics:

- Each account has a unique identifier.
- Every account references an existing user.
- A user can own between one and three accounts.
- Account generation depends on the previously generated user dataset.

Generated attributes include:

- `account_id`
- `user_id`
- `bank_name`
- `account_type`
- `account_status`

**Configured target:** 6,000 accounts.

**Status:** Implemented and validated.

#### C. Device Generator

File:

`src/upi_fraud/data_generation/generators/device_generator.py`

Purpose:

Generates synthetic device records associated with users.

Device information is useful for understanding the relationship between users and the devices used to initiate transactions.

Generated attributes include:

- `device_id`
- `user_id`
- `operating_system`
- `device_model`
- `device_status`
- `registration_date`

**Configured target:** 7,000 devices.

**Status:** Implemented and validated.

#### D. Merchant Generator

File:

`src/upi_fraud/data_generation/generators/merchant_generator.py`

Purpose:

Generates synthetic merchants participating in the simulated UPI environment.

Merchant records provide the foundation for merchant-level transaction analysis and suspicious payment behaviour.

Generated attributes include:

- `merchant_id`
- `merchant_name`
- `merchant_category`
- `city`
- `state`
- `merchant_type`
- `merchant_status`
- `registration_date`

**Configured target:** 300 merchants.

**Status:** Implemented and validated.

#### E. Beneficiary Generator

File:

`src/upi_fraud/data_generation/generators/beneficiary_generator.py`

Purpose:

Generates beneficiary relationships between sender users and recipient bank accounts.

Beneficiary relationships help simulate payment networks and support the identification of suspicious transfer patterns.

Generated attributes include:

- `beneficiary_id`
- `sender_user_id`
- `receiver_account_id`
- `beneficiary_status`

**Configured target:** 10,000 beneficiaries.

**Status:** Implemented and validated.

#### F. Transaction Generator

File:

`src/upi_fraud/data_generation/generators/transaction_generator.py`

Purpose:

Generates synthetic financial transactions connecting the previously generated entities.

Unlike independent entity generators, transaction generation depends on multiple datasets because each transaction must reference valid users, accounts, devices, merchants or beneficiaries according to its transaction type.

Generated attributes include:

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

The generator supports two transaction categories:

- **P2P (Person-to-Person):** Transfers between users.
- **P2M (Person-to-Merchant):** Payments made by users to merchants.

The configured transaction distribution is:

| Transaction Type | Configured Proportion |
|---|---:|
| P2P | 70% |
| P2M | 30% |

The transaction generator establishes relationships between the generated entities and produces transaction records for subsequent fraud simulation and analysis.

**Configured target:** 20,000 transactions.

**Status:** Implemented and validated.

### 7.3 Data Validation

File:

`src/upi_fraud/data_generation/validators/entity_validator.py`

Data validation is an essential part of the generation process.

Generating records is not sufficient. We must also ensure that the generated entities satisfy structural and logical constraints.

The validation functions currently implemented are:

- `validate_users(users, config)`
- `validate_accounts(accounts, users, config)`
- `validate_devices(devices, users, config)`
- `validate_merchants(merchants, config)`
- `validate_beneficiaries(beneficiaries, users, accounts, config)`
- `validate_transactions(transactions, users, accounts, devices, merchants, beneficiaries, config)`

The validation process checks:

- Required fields and non-null constraints.
- Unique identifiers.
- Expected record counts.
- Allowed attribute values.
- Referential integrity.
- Entity relationships.
- Valid transaction types.
- Valid transaction amounts.
- Valid transaction timestamps.
- Sender account ownership.
- Device ownership.
- P2P and P2M transaction-specific relationships.

An important distinction exists between general missing values and conditionally empty transaction fields.

For example:

- P2P transactions require a receiver account, while merchant references should be empty.
- P2M transactions require a merchant reference, while receiver account and beneficiary references should be empty.
- A P2P transaction may have no beneficiary reference when the recipient is not represented as an active saved beneficiary relationship.

These cases are valid by design and should not automatically be treated as data-quality failures.

**Status:** All six entity and transaction validation functions have passed the current validation tests.

### 7.4 Randomness and Reproducibility

The project uses NumPy's random number generation functionality.

A configured random seed of `42` is used to make generation reproducible.

Example:

```python
import numpy as np

rng = np.random.default_rng(42)
```

The same seed and generation configuration allow us to reproduce the same random sequence, provided that the generation operations and their order remain consistent.

This is important for debugging, testing and comparing results across development iterations.

### 7.5 Master Generation Pipeline and Data Export

File:

`src/upi_fraud/data_generation/generators/generator.py`

The master generation pipeline coordinates the individual entity generators and validators.

Instead of executing every generator manually, this module provides a centralized workflow.

The pipeline performs the following operations:

1. Loads the YAML generation configuration.
2. Initializes the NumPy random number generator.
3. Creates the output directory.
4. Generates users.
5. Validates users.
6. Generates accounts and validates their relationships.
7. Generates devices and validates them.
8. Generates merchants and validates them.
9. Generates beneficiaries and validates their relationships.
10. Generates transactions and validates them.
11. Exports the generated datasets.
12. Writes generation metadata.

The master function is:

`generate_all_data()`

Execution command:

```powershell
uv run python -m src.upi_fraud.data_generation.generators.generator
```

#### Current Export Structure

Generated datasets are exported to:

`data/raw/generated/`

Current output files:

```text
data/
└── raw/
    └── generated/
        ├── users.csv
        ├── accounts.csv
        ├── devices.csv
        ├── merchants.csv
        ├── beneficiaries.csv
        ├── transactions.csv
        └── generation_metadata.json
```

CSV is currently the configured export format.

Parquet export was explored, but the PyArrow native library encountered a Windows Application Control restriction. Therefore, Parquet export has been deferred rather than bypassing the system security policy.

The CSV datasets are sufficient for the current development stage.

### 7.6 Fraud Scenario Injection

**Status: Planned — Next development task.**

#### What is Fraud Scenario Injection?

Fraud Scenario Injection is the process of deliberately introducing controlled, structured and explainable fraudulent behaviour into an otherwise normally generated transaction dataset.

The purpose is to create synthetic fraudulent transactions that represent different suspicious behaviours found in digital payment environments.

The transaction generator produces the initial transaction dataset. However, generating transactions alone does not automatically create a meaningful fraud dataset.

For example, a transaction of ₹50,000 is not necessarily fraudulent. It could be a legitimate payment for a particular user.

Similarly, a transaction of ₹500 is not necessarily legitimate. Its context, frequency, device, timing and beneficiary relationship may make it suspicious.

Fraud Scenario Injection addresses this problem by introducing transaction patterns that represent specific fraud behaviours.

Instead of randomly assigning fraud labels to transactions, the system will create fraudulent cases using defined behavioural scenarios.

#### Why Do We Need Fraud Scenario Injection?

A machine learning model requires labelled examples to learn the difference between legitimate and fraudulent behaviour.

Our generated transaction dataset currently represents the normal transaction-generation process. It needs an additional mechanism to introduce controlled fraud patterns and corresponding labels.

Fraud Scenario Injection will help us:

1. Create a labelled synthetic fraud dataset.
2. Represent multiple categories of suspicious behaviour.
3. Simulate realistic transaction-level fraud patterns.
4. Establish explainable fraud labels and reasons.
5. Support model training and evaluation.
6. Test the future fraud detection and investigation workflow.

The objective is not simply to increase the number of fraudulent transactions. It is to create meaningful behavioural patterns that can later be analysed by SQL, feature engineering and machine learning models.

#### Planned Fraud Scenarios

The initial implementation will cover five fraud scenarios.

**1. High-Velocity Transactions**

This scenario represents an account or user initiating an unusually large number of transactions within a short period.

Example:

A user normally performs a few transactions throughout the day. Suddenly, several transactions are initiated within a very short interval.

The unusually high transaction frequency may indicate suspicious activity.

Potential behavioural signals:

- Multiple transactions within a short time window.
- Unusually high transaction frequency.
- Rapid successive transfers.
- Repeated payment attempts.

**2. Unusual Transaction Amount**

This scenario represents a transaction whose amount is significantly different from the user's normal transaction behaviour.

Example:

A user usually performs transactions of a few hundred or a few thousand rupees. A sudden transaction involving a substantially higher amount may be suspicious.

Potential behavioural signals:

- Transaction amount significantly above the user's historical average.
- Unusually large payment compared with previous transactions.
- Sudden deviation from the user's typical transaction range.

The amount alone does not establish fraud. The scenario is intended to represent an unusual deviation from the user's simulated spending behaviour.

**3. Unusual Device Activity**

This scenario represents transactions initiated through devices that are unfamiliar or inconsistent with the user's established device behaviour.

Example:

A user normally performs transactions through a previously registered device. A transaction suddenly originates from a different or suspicious device.

Potential behavioural signals:

- Device unfamiliar to the user.
- Device status inconsistent with normal usage.
- Transaction initiated from a device not previously associated with the user's activity.

This scenario will use the relationship between users and registered devices.

**4. Unusual Transaction Timing**

This scenario represents transactions occurring at times that are unusual compared with the user's normal transaction behaviour.

Example:

A user generally performs transactions during common daytime hours. A sudden series of transactions during an unusual period may be considered suspicious.

Potential behavioural signals:

- Transactions during unusual hours.
- Activity outside the user's established transaction pattern.
- Unexpected changes in transaction timing.

The system will use transaction timestamps to represent these patterns.

**5. Suspicious Beneficiary Activity**

This scenario represents suspicious payment relationships involving beneficiaries.

Example:

A user suddenly transfers money to a newly added or unusual beneficiary, particularly when the transfer behaviour differs from the user's normal payment relationships.

Potential behavioural signals:

- Transfers to unusual beneficiaries.
- Payments involving newly established beneficiary relationships.
- Unexpected changes in recipient patterns.
- Repeated transfers involving suspicious recipient relationships.

This scenario will use the existing beneficiary and account relationships to construct suspicious payment patterns.

#### Planned Fraud Labelling Structure

The fraud injection stage is expected to introduce additional attributes to the transaction dataset.

The initial proposed fields are:

| Field | Purpose |
|---|---|
| `is_fraud` | Binary indicator: 1 for injected fraud and 0 for legitimate transactions |
| `fraud_scenario` | Identifies the primary fraud scenario |
| `fraud_reason` | Describes why the transaction was marked as fraudulent |

Example:

| transaction_id | is_fraud | fraud_scenario | fraud_reason |
|---|---:|---|---|
| TXN_001 | 0 | NULL | NULL |
| TXN_002 | 1 | high_velocity | Multiple transactions within a short interval |
| TXN_003 | 1 | unusual_amount | Amount significantly exceeds the user's normal transaction pattern |
| TXN_004 | 1 | unusual_device | Transaction initiated through an unfamiliar device |
| TXN_005 | 1 | unusual_timing | Transaction occurred during an unusual activity period |
| TXN_006 | 1 | suspicious_beneficiary | Unusual beneficiary relationship detected |

*These are illustrative examples of the intended output structure, not records already generated by the project.*

#### Fraud Ratio and Scenario Distribution

The current configuration specifies a target fraud ratio of 5%.

With 20,000 generated transactions, this corresponds to approximately:

```text
Total Transactions       = 20,000
Target Fraud Ratio       = 5%
Target Fraud Transactions = 1,000
Target Legitimate Transactions = 19,000
```

The fraud configuration also defines scenario weights and enabled scenarios.

These weights will be used to distribute the target fraudulent transactions across the enabled scenarios.

The implementation must ensure that the overall fraud ratio is controlled and that transactions are not accidentally counted multiple times simply because different suspicious conditions overlap.

For the initial implementation, each injected fraudulent transaction will receive one primary fraud scenario. Additional suspicious indicators can be considered separately in future extensions.

#### Planned Injection Workflow

```text
Generated Transaction Dataset
             |
             v
       Fraud Configuration
             |
             v
     Determine Fraud Target
             |
             v
    Distribute Fraud Scenarios
             |
     +-------+-------+-------+-------+
     |       |       |       |       |
     v       v       v       v       v
  High    Unusual  Unusual  Unusual Suspicious
 Velocity  Amount  Device   Timing Beneficiary
     |       |       |       |       |
     +-------+-------+-------+-------+
             |
             v
   Apply Controlled Fraud Patterns
             |
             v
       Assign Fraud Labels
             |
             v
     Validate Injected Dataset
             |
             v
      Export Labelled Dataset
```

#### Planned Implementation Module

The fraud injection functionality will be developed separately from the transaction generator.

Proposed module:

`src/upi_fraud/data_generation/generators/fraud_scenario_injector.py`

This separation is intentional.

The transaction generator is responsible for generating the underlying transaction records, whereas the fraud scenario injector is responsible for introducing controlled suspicious behaviour and assigning fraud-related labels.

The injection process will be designed to preserve:

- Valid transaction references.
- Existing entity relationships.
- Transaction-level data integrity.
- The configured fraud ratio.
- Scenario allocation rules.
- Reproducibility through controlled randomness.

The generated fraud dataset will later become the foundation for feature engineering, machine learning model development and fraud investigation.

### 7.7 Current Data Storage Behaviour

The master generation pipeline now exports generated datasets instead of keeping the entire output only in memory.

The current workflow is:

```text
Entity Generators
       |
       v
Generated Data in Memory
       |
       v
Entity Validators
       |
       v
Master Generation Pipeline
       |
       v
CSV Export
       |
       v
data/raw/generated/
       |
       v
Future Data Ingestion
       |
       v
PostgreSQL
```

At this stage, the generated CSV files represent the raw synthetic datasets.

PostgreSQL integration and the subsequent data ingestion process have not yet been implemented.

---

## 8. Repository Structure

The project follows a modular directory structure.

The following tree distinguishes implemented modules from planned directories. Some directories are reserved for future development.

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
│   │       ├── transactions.csv
│   │       └── generation_metadata.json
│   │
│   ├── processed/
│   └── features/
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
│
├── scripts/
│
├── src/
│   └── upi_fraud/
│       │
│       ├── data_generation/
│       │   │
│       │   ├── generators/
│       │   │   ├── user_generator.py
│       │   │   ├── account_generator.py
│       │   │   ├── device_generator.py
│       │   │   ├── merchant_generator.py
│       │   │   ├── beneficiary_generator.py
│       │   │   ├── transaction_generator.py
│       │   │   ├── generator.py
│       │   │   └── fraud_scenario_injector.py  # Planned
│       │   │
│       │   ├── validators/
│       │   │   └── entity_validator.py
│       │   │
│       │   ├── distributions/
│       │   ├── scenarios/
│       │   └── exporters/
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

*The tree includes the current generated output files and the proposed fraud injector as a planned module. Future directories may remain empty until their implementation begins.*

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

### Running Synthetic Data Generation

Execute the master generation pipeline:

```powershell
uv run python -m src.upi_fraud.data_generation.generators.generator
```

The generated datasets are saved under:

```text
data/raw/generated/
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

Data generation, fraud injection, validation, persistence, analytics and model development should remain separate responsibilities.

**5. Configuration-Driven Development**

Parameters should be configurable rather than unnecessarily hardcoded.

**6. Explainability**

Fraud predictions should eventually provide interpretable information rather than functioning as unexplained classifications.

**7. Incremental Development**

Every component should be implemented, tested and documented before being treated as complete.

**8. Behavioural Realism**

Synthetic fraudulent transactions should represent meaningful behavioural patterns rather than relying exclusively on random fraud labels.

---

## 11. Documentation Strategy

Detailed documentation will be maintained alongside the implementation.

The documentation system will contain three levels:

### A. Project-Level Documentation

The root README explains the overall platform, architecture, development progress and setup.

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

After completing synthetic data generation and fraud scenario injection, the development roadmap is:

1. Complete fraud scenario injection and fraud labelling.
2. Validate the final synthetic fraud dataset.
3. Complete the data-generation phase documentation.
4. Implement the data ingestion pipeline.
5. Establish PostgreSQL database models and relationships.
6. Build SQL-based analytical workflows.
7. Perform exploratory data analysis.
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

GitHub: [https://github.com/Nikhil09052007/UPI-Fraud-Intelligence-Platform](https://github.com/Nikhil09052007/UPI-Fraud-Intelligence-Platform)

**Project Status:** Active Development

**Last Documentation Update:** 23 December 2026

**Note:** This README is a living document. Implementation status, architecture, technical documentation and development progress will be updated as new components are completed and validated.