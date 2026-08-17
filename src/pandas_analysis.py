import pandas as pd

# Read datasets
customers = pd.read_csv("data/customers.csv")
accounts = pd.read_csv("data/accounts.csv")
transactions = pd.read_csv("data/transactions.csv")

# Display basic information
print("===== CUSTOMERS =====")
print(customers.head())

print("\n===== ACCOUNTS =====")
print(accounts.head())

print("\n===== TRANSACTIONS =====")
print(transactions.head())

# Dataset shapes
print("\n===== SHAPES =====")
print("Customers:", customers.shape)
print("Accounts:", accounts.shape)
print("Transactions:", transactions.shape)

# Dataset information
print("\n===== CUSTOMER INFO =====")
print(customers.info())

print("\n===== ACCOUNT INFO =====")
print(accounts.info())

print("\n===== TRANSACTION INFO =====")
print(transactions.info())

#  DATA CLEANING 
print("\n===== MISSING VALUES =====")
print("Customers:")
print(customers.isnull().sum())

print("\nAccounts:")
print(accounts.isnull().sum())

print("\nTransactions:")
print(transactions.isnull().sum())

# Check duplicate rows
print("\n===== DUPLICATES =====")

print("Customer duplicates:", customers.duplicated().sum())
print("Account duplicates:", accounts.duplicated().sum())
print("Transaction duplicates:", transactions.duplicated().sum())

# Convert transaction date
transactions["Transaction_Date"] = pd.to_datetime(
    transactions["Transaction_Date"]
)

print("\n===== DATA TYPES AFTER CLEANING =====")
print(transactions.dtypes)

#  BASIC TRANSACTION ANALYSIS 
print("\n===== TRANSACTION ANALYSIS =====")
# Total transaction amount
total_transaction_amount = transactions["Amount"].sum()

print("Total Transaction Amount:",
      round(total_transaction_amount, 2))

# Average transaction amount
average_transaction = transactions["Amount"].mean()

print("Average Transaction Amount:",
      round(average_transaction, 2))

# Highest transaction
highest_transaction = transactions["Amount"].max()

print("Highest Transaction:",
      round(highest_transaction, 2))

# Lowest transaction
lowest_transaction = transactions["Amount"].min()

print("Lowest Transaction:",
      round(lowest_transaction, 2))

# Number of transactions
total_transactions = transactions.shape[0]

print("Total Transactions:",
      total_transactions)

#  TRANSACTION TYPE ANALYSIS 

print("\n===== TRANSACTION TYPE ANALYSIS =====")

transaction_type_summary = (
    transactions
    .groupby("Transaction_Type")
    .agg(
        Transaction_Count=("Transaction_ID", "count"),
        Total_Amount=("Amount", "sum"),
        Average_Amount=("Amount", "mean")
    )
    .round(2)
    .sort_values("Total_Amount", ascending=False)
)

print(transaction_type_summary)

#  MERGE DATASETS 

print("\n===== MERGING DATASETS =====")

# Merge transactions with customers
transaction_customer = transactions.merge(
    customers,
    on="Customer_ID",
    how="left"
)

print("\n===== TRANSACTIONS + CUSTOMERS =====")
print(transaction_customer.head())

# Merge with accounts
banking_data = transaction_customer.merge(
    accounts,
    on="Customer_ID",
    how="left"
)

print("\n===== COMPLETE BANKING DATA =====")
print(banking_data.head())

print("\n===== COMPLETE DATA SHAPE =====")
print(banking_data.shape)

#  CUSTOMER ANALYSIS 
print("\n===== CUSTOMER-LEVEL ANALYSIS =====")

customer_summary = (
    banking_data
    .groupby(["Customer_ID", "Name"])
    .agg(
        Transaction_Count=("Transaction_ID", "count"),
        Total_Transaction_Amount=("Amount", "sum"),
        Average_Transaction_Amount=("Amount", "mean")
    )
    .round(2)
    .sort_values(
        "Total_Transaction_Amount",
        ascending=False
    )
)

print(customer_summary.head(10))

#  MONTHLY ANALYSIS 
print("\n===== MONTHLY TRANSACTION ANALYSIS =====")

# Create a month column
banking_data["Month"] = (
    banking_data["Transaction_Date"]
    .dt.to_period("M")
)

monthly_summary = (
    banking_data
    .groupby("Month")
    .agg(
        Transaction_Count=("Transaction_ID", "count"),
        Total_Amount=("Amount", "sum"),
        Average_Amount=("Amount", "mean")
    )
    .round(2)
    .sort_index()
)

print(monthly_summary)

#  ACCOUNT TYPE ANALYSIS 
print("\n===== ACCOUNT TYPE ANALYSIS =====")

account_type_summary = (
    banking_data
    .groupby("Account_Type")
    .agg(
        Customer_Count=("Customer_ID", "nunique"),
        Transaction_Count=("Transaction_ID", "count"),
        Total_Amount=("Amount", "sum"),
        Average_Transaction=("Amount", "mean")
    )
    .round(2)
    .sort_values("Total_Amount", ascending=False)
)

print(account_type_summary)

#  SUSPICIOUS TRANSACTION ANALYSIS 
print("\n===== SUSPICIOUS TRANSACTIONS =====")

# Calculate the average transaction amount
average_amount = banking_data["Amount"].mean()

# Calculate standard deviation
std_amount = banking_data["Amount"].std()

# Define suspicious transaction threshold
suspicious_limit = average_amount + (2 * std_amount)

print("Average Transaction:", round(average_amount, 2))
print("Standard Deviation:", round(std_amount, 2))
print("Suspicious Limit:", round(suspicious_limit, 2))

# Find suspicious transactions
suspicious_transactions = banking_data[
    banking_data["Amount"] > suspicious_limit
]

print("\nNumber of Suspicious Transactions:")
print(len(suspicious_transactions))

print("\nTop Suspicious Transactions:")
print(
    suspicious_transactions[
        [
            "Transaction_ID",
            "Customer_ID",
            "Name",
            "Amount",
            "Transaction_Type",
            "Transaction_Date"
        ]
    ]
    .sort_values("Amount", ascending=False)
    .head(10)
)

# ==================== EXPORT CLEANED DATA ====================

banking_data.to_csv(
    "output/banking_analysis.csv",
    index=False
)

print("\nBanking analysis data saved successfully!")