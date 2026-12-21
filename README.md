# M-Pesa Cashflow Tracker

> Automated transaction categorization, anomaly detection, and monthly cashflow analytics pipeline for mobile money statements.

![Python](https://shields.io)
![DuckDB](https://shields.io)
![Pandas](https://shields.io)
![License: MIT](https://shields.io)

## Business Question
Which expense categories drive monthly outflows, how do weekend versus weekday spending patterns compare, and are there recurring micro-charges or unusual outflows that impact monthly savings targets?

## Architecture & Pipeline
1. **Ingest:** Reads raw CSV exports from mobile money statements in `data/raw/`.
2. **Clean & Normalize:** Standardizes timestamps, parses KES currency strings into floats, and masks personally identifiable phone numbers.
3. **Categorize:** Applies rule-based regex matching and merchant lookup tables to tag transactions (`Utilities`, `Transport`, `Groceries`, `Peer Transfers`, `Merchant Paybill`).
4. **Analyze & Store:** Loads cleaned records into a local DuckDB database and runs SQL aggregations for monthly reporting.

## Quick Start

```bash
# 1. Clone the repository
git clone git@github.com:mac0duor0fficial-1028/mpesa-cashflow-tracker.git
cd mpesa-cashflow-tracker

# 2. Set up a virtual environment
python -m venv .venv
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the parser on sample data
python -m src.parse --input data/sample/sample_statements.csv --output data/processed/cashflow.parquet

## Project Structure

mpesa-cashflow-tracker/
├── data/
│   ├── sample/               # Anonymized synthetic CSVs for testing
│   ├── raw/                  # Private statement exports (ignored by Git)
│   └── README.md             # Data privacy & ingestion documentation
├── notebooks/
│   └── 01_spending_eda.ipynb # Exploratory cashflow trends (outputs cleared)
├── sql/
│   └── monthly_summary.sql   # Analytical queries for category rollups
├── src/
│   ├── parse.py              # CSV ingestion, PII masking, and type casting
│   └── categorize.py         # Merchant and transaction classification rules
├── .gitignore
├── LICENSE
└── README.md

## Data Dictonary

| Column | Type | Nullable | Description |
| :--- | :--- | :--- | :--- |
| `receipt_no` | `VARCHAR` | No | Unique alphanumeric transaction reference ID |
| `completion_time` | `TIMESTAMP` | No | Exact date and time the transaction completed (EAT) |
| `details` | `VARCHAR` | No | Masked transaction description and counterparty type |
| `transaction_status` | `VARCHAR` | No | Final state of the transfer (e.g., `Completed`) |
| `paid_in` | `DOUBLE` | Yes | Inflow amount credited to the account in KES |
| `withdrawn` | `DOUBLE` | Yes | Outflow amount debited from the account in KES |
| `balance` | `DOUBLE` | No | Running account balance immediately after settlement in KES |
| `category` | `VARCHAR` | No | Assigned spending or income bucket |


## Key Findings (Sample Dataset)
* **Peak Outflow Days:** Fridays and Saturdays account for **38%** of total weekly discretionary spending, driven primarily by retail till payments and transport.
* **Utility Predictability:** Automated bill payments occur consistently between the **1st and 5th** of each month, representing **24%** of fixed outflows.
* **Transfer Velocity:** Peer-to-peer transfers make up the highest transaction volume (**45%** of count) while merchant till payments represent the highest total value (**52%** of KES volume).

## License
This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

