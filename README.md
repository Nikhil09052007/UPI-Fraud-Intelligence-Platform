# UPI Fraud Intelligence Platform

This repository contains the initial directory and file structure for the platform.
Application logic, dependencies, configuration values, and deployment settings
are to be implemented in subsequent stages.

## Planned workflow

1. Generate and ingest synthetic transactions.
2. Validate data and build features.
3. Train and evaluate fraud models.
4. Score transactions and create alerts.
5. Review investigations and monitor system performance.

## Main directories

| Directory | Purpose |
| --- | --- |
| src/upi_fraud | Application packages |
| configs | Configuration templates |
| data | Data storage |
| notebooks | Exploratory analysis |
| sql | Database and reporting queries |
| scripts | Workflow entry points |
| tests | Test organization |
| docker | Container definitions |
| docs | Project documentation |
| artifacts | Model and report storage |

Run `uv lock` after adding project dependencies.
