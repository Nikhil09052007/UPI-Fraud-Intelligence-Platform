# UPI Fraud Intelligence Platform

### An End-to-End Intelligent System for UPI Transaction Monitoring, Fraud Detection, Risk Assessment and Investigation

\<p align="center">   \<img src="[https://img.shields.io/badge/Python-3.12-blue?logo=python](https://img.shields.io/badge/Python-3.12-blue?logo=python)" />   \<img src="[https://img.shields.io/badge/Status-In%20Development-orange](https://img.shields.io/badge/Status-In%20Development-orange)" />   \<img src="[https://img.shields.io/badge/Architecture-Modular%20Monolith-purple](https://img.shields.io/badge/Architecture-Modular%20Monolith-purple)" />   \<img src="[https://img.shields.io/badge/Data-Synthetic-lightgrey](https://img.shields.io/badge/Data-Synthetic-lightgrey)" /> \</p>

---

## 1. Project Overview

The **UPI Fraud Intelligence Platform** is an end-to-end data engineering, machine learning and fraud intelligence project designed to simulate how a modern digital payment ecosystem can monitor transactions, identify suspicious behaviour, evaluate fraud risks and support investigation.

The project aims to go beyond conventional fraud detection models that simply classify transactions as fraudulent or legitimate.

Instead, it focuses on developing a complete operational workflow that connects synthetic data generation, data validation, database management, transaction processing, machine learning, explainable AI, risk intelligence and interactive monitoring.

The system will simulate a UPI-like ecosystem containing users, bank accounts, devices, merchants, beneficiaries and financial transactions.

Using this simulated environment, we will develop an intelligent platform capable of identifying suspicious transaction patterns and providing meaningful information to support fraud investigation.

**Important:** All initially generated records are synthetic. They do not represent actual UPI transactions, bank customers or financial institutions.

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

*This represents the intended end-to-end architecture. Components beyond the current data-generation implementation are planned, not yet operational.*

## 5. Technology Stack

The project is designed around the following technologies.

| Technology   | Responsibility                             |
| ------------ | ------------------------------------------ |
| Python 3.12  | Primary programming language               |
| uv           | Dependency and environment management      |
| NumPy        | Numerical operations and random generation |
| Pandas       | Structured data manipulation               |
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
| Plotly       | Data visualization                         |
| MLflow       | Experiment tracking and model management   |
| Pytest       | Automated testing                          |
| Docker       | Containerization and deployment            |

The technologies listed above represent the project's intended stack. Their implementation will be documented as each component is developed.

## 6. Project Development Progress

Development is organized into multiple phases.

Each phase will be considered complete only after its implementation, testing and corresponding technical documentation are finished.

| Phase | Description                                 | Status      |
| ----- | ------------------------------------------- | ----------- |
| 01    | Project Foundation and Environment Setup    | Completed   |
| 02    | Synthetic Data Generation                   | In Progress |
| 03    | Data Ingestion Pipeline                     | Planned     |
| 04    | PostgreSQL Database Integration             | Planned     |
| 05    | Exploratory Data Analysis and SQL Analytics | Planned     |
| 06    | Feature Engineering                         | Planned     |
| 07    | Machine Learning Development                | Planned     |
| 08    | Explainable AI                              | Planned     |
| 09    | Risk Intelligence and Scoring               | Planned     |
| 10    | FastAPI Development                         | Planned     |
| 11    | Fraud Investigation System                  | Planned     |
| 12    | Streamlit Dashboard                         | Planned     |
| 13    | Testing and Monitoring                      | Planned     |
| 14    | Docker and Deployment                       | Planned     |
| 15    | Final Integration and Documentation         | Planned     |

---

## 7. Current Implementation: Synthetic Data Generation

**Current development focus**

The first major implementation stage is building a synthetic UPI ecosystem.

Before generating transactions, we need to establish the entities that participate in the payment environment and define their relationships.

For example:

- A user owns one or more bank accounts.
- A user can register multiple devices.
- A merchant can receive payments.
- A user can transfer money to different beneficiaries.
- Transactions connect these entities.

This entity-based approach will help us generate interconnected records rather than unrelated random datasets.

### 7.1 Configuration-Driven Generation

The generation process is designed to use:

`configs/data_generation.yaml`

This file centralizes generation parameters such as:

- Random seed.
- Target entity counts.
- Development environment settings.
- Entity-specific generation parameters.
- Transaction generation targets.
- Fraud ratio targets.

Initial configured targets:

| Entity             | Configured Target |
| ------------------ | ----------------: |
| Users              |             5,000 |
| Bank Accounts      |             6,000 |
| Devices            |             7,000 |
| Merchants          |               300 |
| Beneficiaries      |            10,000 |
| Transactions       |            20,000 |
| Target Fraud Ratio |                5% |

These are configuration targets, not claims that all datasets have already been generated.

### 7.2 Implemented Components

#### A. User Generator

File:

`src/upi_fraud/data_generation/generators/user_generator.py`

Purpose:

Generates synthetic user records for the simulated payment ecosystem.

The generated user information includes attributes such as:

- User identifiers.
- Age.
- Location.
- Registration dates.

The generator uses configuration-driven parameters and controlled randomness.

**Configured target:** 5,000 users.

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

**Configured target:** 6,000 accounts.

#### C. Device Generator

File:

`src/upi_fraud/data_generation/generators/device_generator.py`

Purpose:

Designed to generate device records associated with users.

This component is part of the current entity-generation development stage. Its final implementation and validation will be recorded after completion.

**Configured target:** 7,000 devices.

#### D. Merchant Generator

File:

`src/upi_fraud/data_generation/generators/merchant_generator.py`

Purpose:

Designed to represent merchants participating in the simulated UPI environment.

Merchant records will provide the foundation for merchant-level transaction analysis and suspicious payment behaviour.

**Configured target:** 300 merchants.

#### E. Beneficiary Generator

File:

`src/upi_fraud/data_generation/generators/beneficiary_generator.py`

Purpose:

Designed to represent recipients of transactions.

Beneficiary relationships will help simulate payment networks and support the identification of suspicious transfer patterns.

**Configured target:** 10,000 beneficiaries.

#### F. Transaction Generator

Planned module:

`src/upi_fraud/data_generation/generators/transaction_generator.py`

Purpose:

Will generate transaction records connecting the previously generated entities.

This component will eventually simulate transaction amounts, timestamps, sender and receiver relationships, transaction statuses and fraud-related patterns.

**Configured target:** 20,000 transactions.

### 7.3 Data Validation

File:

`src/upi_fraud/data_generation/validators/entity_validator.py`

Data validation is an essential part of the generation process.

Generating records is not sufficient. We must also ensure that the generated entities satisfy structural and logical constraints.

The validation work includes checks for:

- Required fields.
- Missing values.
- Unique identifiers.
- Expected record counts.
- Allowed attribute values.
- Referential integrity.
- Entity relationships.

Currently implemented validation functions include:

- `validate_users()`
- `validate_accounts()`

Device validation is also being developed as part of the current entity-generation work.

For example, account validation checks whether account records reference valid users.

This prevents orphaned account records from entering subsequent stages of the system.

### 7.4 Randomness and Reproducibility

The project uses NumPy's random number generation functionality.

A configured random seed of `42` is used to make generation reproducible.

Example:

```python
import numpy as np

rng = np.random.default_rng(42)
```

The same seed and generation configuration allow us to reproduce the same random sequence, provided that the generation operations and their order remain consistent.

### 7.5 Current Data Storage Behaviour

At this stage, generated records are maintained in memory.

Individual entity generators are responsible for generating records, not independently exporting or storing them.

The intended future workflow is:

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
Data Export / Ingestion
       |
       v
PostgreSQL
```

The planned raw-data export directory is:

`data/raw/generated/`

The final export format and master pipeline will be implemented in a subsequent development step.

---

## 8. Repository Structure

The project follows a modular directory structure.

The following is the planned repository organization. Some directories and modules are placeholders for future development.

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
│       │   ├── generators/
│       │   │   ├── user_generator.py
│       │   │   ├── account_generator.py
│       │   │   ├── device_generator.py
│       │   │   ├── merchant_generator.py
│       │   │   ├── beneficiary_generator.py
│       │   │   └── transaction_generator.py
│       │   │
│       │   ├── validators/
│       │   │   └── entity_validator.py
│       │   │
│       │   ├── distributions/
│       │   ├── scenarios/
│       │   ├── exporters/
│       │   └── pipeline.py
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
    ├── pipeline.md
    │
    ├── generators/
    │   ├── user_generator.md
    │   ├── account_generator.md
    │   ├── device_generator.md
    │   ├── merchant_generator.md
    │   ├── beneficiary_generator.md
    │   └── transaction_generator.md
    │
    └── validators/
        └── entity_validator.md
```

Each module document will explain its purpose, internal implementation, underlying concepts, dependencies, data relationships, execution and validation.

Documentation will be updated as development progresses.

---

## 12. Future Development

After completing synthetic data generation, the development roadmap is:

1. Complete the entity-generation and validation pipeline.
2. Implement data export and ingestion.
3. Establish PostgreSQL database models and relationships.
4. Build SQL-based analytical workflows.
5. Perform exploratory data analysis.
6. Develop behavioural and transaction-level features.
7. Train and evaluate fraud detection models.
8. Integrate SHAP-based explainability.
9. Develop risk scoring and intelligence mechanisms.
10. Build FastAPI endpoints.
11. Implement fraud investigation workflows.
12. Develop an interactive Streamlit dashboard.
13. Introduce automated testing and monitoring.
14. Containerize and deploy the application.
15. Complete system integration and technical documentation.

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
