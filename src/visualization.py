import pandas as pd
import matplotlib.pyplot as plt

# READ DATA 
transactions = pd.read_csv(
    "data/transactions.csv"
)

transactions["Transaction_Date"] = pd.to_datetime(
    transactions["Transaction_Date"]
)

#  1. TRANSACTION TYPE CHART 

transaction_type = (
    transactions
    .groupby("Transaction_Type")["Amount"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(8, 5))

transaction_type.plot(kind="bar")

plt.title("Transaction Amount by Transaction Type")
plt.xlabel("Transaction Type")
plt.ylabel("Total Amount")

plt.tight_layout()

plt.savefig(
    "output/transaction_type_analysis.png"
)

plt.show()


#  2. MONTHLY TRANSACTION TREND 

monthly_transactions = (
    transactions
    .groupby(
        transactions["Transaction_Date"].dt.to_period("M")
    )["Amount"]
    .sum()
)

monthly_transactions.index = (
    monthly_transactions.index.astype(str)
)

plt.figure(figsize=(10, 5))

monthly_transactions.plot(kind="line", marker="o")

plt.title("Monthly Transaction Trend")
plt.xlabel("Month")
plt.ylabel("Total Transaction Amount")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
    "output/monthly_transaction_trend.png"
)

plt.show()


#  3. TRANSACTION TYPE COUNT 
transaction_count = (
    transactions["Transaction_Type"]
    .value_counts()
)

plt.figure(figsize=(8, 5))

transaction_count.plot(kind="bar")

plt.title("Number of Transactions by Type")
plt.xlabel("Transaction Type")
plt.ylabel("Number of Transactions")

plt.tight_layout()

plt.savefig(
    "output/transaction_type_count.png"
)

plt.show()


print("All visualizations created successfully!")