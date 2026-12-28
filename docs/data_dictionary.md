# Synthetic Data Dictionary

This dictionary describes the generated educational data in `data/raw/generated/`. It is synthetic and does not represent actual UPI or bank activity.

## Entity tables

| File | Rows | Columns | Meaning |
|---|---:|---:|---|
| `users.csv` | 5,000 | 5 | Synthetic people who initiate transactions. `user_id` is the user key; age, city, state, and registration date describe the synthetic profile. |
| `accounts.csv` | 6,000 | 5 | Synthetic bank accounts. `account_id` is the account key and `user_id` links the account to its owner. |
| `devices.csv` | 7,000 | 6 | Synthetic registered devices. `device_id` is the device key and `user_id` identifies its owner. |
| `merchants.csv` | 300 | 8 | Synthetic merchants. `merchant_id` is the merchant key; the remaining fields describe category, location, type, status, and registration date. |
| `beneficiaries.csv` | 10,000 | 4 | Saved payment relationships. `beneficiary_id` is the relationship key; `sender_user_id` identifies the sender and `receiver_account_id` the saved recipient account. |

## Transaction tables

`transactions_base.csv` has 20,000 generated transactions before fraud injection. `transactions.csv` has the same 20,000 transaction IDs after fraud injection and adds the fraud label and scenario metadata.

| Column | Meaning and interpretation |
|---|---|
| `transaction_id` | Unique synthetic transaction identifier. |
| `sender_user_id` | User initiating the transaction. |
| `sender_account_id` | Account used by the sender. |
| `receiver_account_id` | Receiving account for P2P transactions. It is structurally empty for P2M transactions. |
| `beneficiary_id` | Saved beneficiary relationship, when one is used. P2P may be empty when the sender pays an account that is not saved as an active beneficiary; P2M is empty. |
| `merchant_id` | Merchant for P2M transactions. It is structurally empty for P2P transactions. |
| `device_id` | Device used to initiate the transaction. |
| `transaction_type` | `P2P` for person-to-person or `P2M` for person-to-merchant. |
| `amount` | Synthetic transaction amount, in the generated currency unit (displayed as INR in charts). |
| `timestamp` | Synthetic transaction timestamp. |
| `payment_channel` | Simulated initiation channel, such as QR code, UPI ID, or mobile number. |
| `transaction_status` | Simulated processing outcome such as success, failed, or pending. |
| `is_fraud` | Target label: `1` for an injected fraud scenario and `0` for a legitimate synthetic transaction. Do not use as a prediction feature. |
| `fraud_scenario` | Injected scenario name for fraud rows; empty for legitimate rows. Target metadata, not a prediction feature. |
| `fraud_reason` | Human-readable reason attached to injected fraud rows; empty for legitimate rows. Target metadata, not a prediction feature. |

## Null semantics

Nulls in transaction relationship columns are conditional, not automatically data defects:

- P2P requires a receiving account and has no merchant ID.
- P2M requires a merchant ID and has no receiver-account or beneficiary ID in this schema.
- P2P beneficiary ID is optional when the recipient account is not a saved active beneficiary.
- Fraud scenario and reason are intentionally empty on legitimate rows.

The EDA reports these nulls by transaction type. They must not be blindly imputed.

## Modeling boundary

Use transaction-time fields and leakage-safe behavioral features as predictors. Keep `is_fraud`, `fraud_scenario`, and `fraud_reason` out of the feature matrix. These labels and descriptions exist only for synthetic evaluation and investigation.
