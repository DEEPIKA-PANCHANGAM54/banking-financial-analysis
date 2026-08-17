# 🏦 Banking & Financial Transaction Analysis

A Python-based banking analytics project that combines Object-Oriented Programming, NumPy, Pandas, Polars, SQL/SQLite, and Matplotlib to generate, process, analyze, and visualize financial transaction data.

## 📌 Project Overview

This project simulates a banking environment with customers, accounts, and financial transactions.

It demonstrates how Python can be used to:

- Manage banking objects using OOP
- Generate realistic financial datasets
- Clean and analyze data
- Perform customer and transaction analysis
- Detect unusually large transactions
- Compare Pandas and Polars workflows
- Store and query banking data using SQLite
- Create financial visualizations
- Export results to CSV and Parquet

## 🛠️ Technologies Used

- Python
- Object-Oriented Programming (OOP)
- NumPy
- Pandas
- Polars
- SQLite
- SQL
- Matplotlib
- CSV
- Parquet

## 📂 Project Structure

```text
banking-financial-analysis/
│
├── data/
│   ├── customers.csv
│   ├── accounts.csv
│   └── transactions.csv
│
├── database/
│   └── banking.db
│
├── output/
│   ├── banking_analysis.csv
│   ├── polars_banking_analysis.csv
│   ├── polars_banking_analysis.parquet
│   ├── transaction_type_analysis.png
│   ├── monthly_transaction_trend.png
│   └── transaction_type_count.png
│
├── src/
│   ├── models/
│   │   ├── account.py
│   │   ├── bank.py
│   │   ├── current_account.py
│   │   ├── customer.py
│   │   ├── savings_account.py
│   │   ├── transaction.py
│   │   └── __init__.py
│   │
│   ├── services/
│   │   └── banking_service.py
│   │
│   ├── main.py
│   ├── data_generator.py
│   ├── pandas_analysis.py
│   ├── polars_analysis.py
│   ├── sql_analysis.py
│   ├── database.py
│   └── visualization.py
│
├── .gitignore
├── requirements.txt
└── README.md