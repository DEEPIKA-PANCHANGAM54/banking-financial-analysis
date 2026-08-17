import sqlite3
import pandas as pd


# ==================== DATABASE CONNECTION ====================

connection = sqlite3.connect("database/banking.db")

cursor = connection.cursor()

print("Database connected successfully")


# ==================== CREATE TABLES ====================

cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    customer_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    phone TEXT NOT NULL
)
""")


cursor.execute("""
CREATE TABLE IF NOT EXISTS accounts (
    account_number TEXT PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    account_type TEXT NOT NULL,
    balance REAL NOT NULL,

    FOREIGN KEY (customer_id)
    REFERENCES customers(customer_id)
)
""")


cursor.execute("""
CREATE TABLE IF NOT EXISTS transactions (
    transaction_id TEXT PRIMARY KEY,
    account_number TEXT NOT NULL,
    transaction_type TEXT NOT NULL,
    amount REAL NOT NULL,
    transaction_date TEXT NOT NULL,

    FOREIGN KEY (account_number)
    REFERENCES accounts(account_number)
)
""")


# ==================== CLEAR OLD DATA ====================

cursor.execute("DELETE FROM transactions")
cursor.execute("DELETE FROM accounts")
cursor.execute("DELETE FROM customers")


# ==================== READ CSV FILES ====================

customers = pd.read_csv(
    "data/customers.csv"
)

accounts = pd.read_csv(
    "data/accounts.csv"
)

transactions = pd.read_csv(
    "data/transactions.csv"
)


# ==================== INSERT CUSTOMERS ====================

customers = customers.rename(
    columns={
        "Customer_ID": "customer_id",
        "Name": "name",
        "Email": "email",
        "Phone": "phone"
    }
)

customers.to_sql(
    "customers",
    connection,
    if_exists="append",
    index=False
)


# ==================== INSERT ACCOUNTS ====================

accounts = accounts.rename(
    columns={
        "Account_Number": "account_number",
        "Customer_ID": "customer_id",
        "Account_Type": "account_type",
        "Balance": "balance"
    }
)

accounts.to_sql(
    "accounts",
    connection,
    if_exists="append",
    index=False
)


# ==================== PREPARE TRANSACTIONS ====================

transactions = transactions.rename(
    columns={
        "Transaction_ID": "transaction_id",
        "Customer_ID": "customer_id",
        "Amount": "amount",
        "Transaction_Type": "transaction_type",
        "Transaction_Date": "transaction_date"
    }
)


# Add account number using Customer_ID
account_mapping = accounts[
    ["customer_id", "account_number"]
]

transactions = transactions.merge(
    account_mapping,
    on="customer_id",
    how="left"
)


transactions = transactions[
    [
        "transaction_id",
        "account_number",
        "transaction_type",
        "amount",
        "transaction_date"
    ]
]


# ==================== INSERT TRANSACTIONS ====================

transactions.to_sql(
    "transactions",
    connection,
    if_exists="append",
    index=False
)


# ==================== SAVE ====================

connection.commit()


# ==================== CHECK RECORD COUNTS ====================

cursor.execute(
    "SELECT COUNT(*) FROM customers"
)

customer_count = cursor.fetchone()[0]


cursor.execute(
    "SELECT COUNT(*) FROM accounts"
)

account_count = cursor.fetchone()[0]


cursor.execute(
    "SELECT COUNT(*) FROM transactions"
)

transaction_count = cursor.fetchone()[0]


print("\n===== DATABASE RECORD COUNTS =====")

print("Customers:", customer_count)
print("Accounts:", account_count)
print("Transactions:", transaction_count)


# ==================== CLOSE ====================

connection.close()

print("\nData inserted successfully!")
print("Database connection closed")