import polars as pl

#  READ DATA 
transactions = pl.read_csv("data/transactions.csv")

customers = pl.read_csv("data/customers.csv")

accounts = pl.read_csv("data/accounts.csv")

print("===== TRANSACTION DATA =====")
print(transactions.head())

print("\n===== SHAPE =====")
print(transactions.shape)

print("\n===== SCHEMA =====")
print(transactions.schema)

#  DATA CLEANING 
transactions = transactions.with_columns(
    pl.col("Transaction_Date").str.to_date()
)

print("\n===== AFTER DATE CONVERSION =====")
print(transactions.schema)

#  BASIC ANALYSIS 
print("\n===== TOTAL TRANSACTION AMOUNT =====")

total_amount = transactions["Amount"].sum()

print(total_amount)

print("\n===== AVERAGE TRANSACTION AMOUNT =====")

average_amount = transactions["Amount"].mean()

print(average_amount)

print("\n===== HIGHEST TRANSACTION =====")

highest_amount = transactions["Amount"].max()

print(highest_amount)

print("\n===== LOWEST TRANSACTION =====")

lowest_amount = transactions["Amount"].min()

print(lowest_amount)

print("\n===== TOTAL TRANSACTIONS =====")

print(transactions.height)

#  TRANSACTION TYPE ANALYSIS 
transaction_type_summary = (
    transactions
    .group_by("Transaction_Type")
    .agg(
        pl.len().alias("Transaction_Count"),
        pl.col("Amount").sum().alias("Total_Amount"),
        pl.col("Amount").mean().alias("Average_Amount")
    )
    .sort("Total_Amount",descending=True)
)

print("\n===== TRANSACTION TYPE ANALYSIS =====")
print(transaction_type_summary)

#  CUSTOMER ANALYSIS 
customer_summary = (
    transactions
    .group_by("Customer_ID")
    .agg(
        pl.len().alias("Transaction_Count"),

        pl.col("Amount")
        .sum()
        .alias("Total_Transaction_Amount"),

        pl.col("Amount")
        .mean()
        .alias("Average_Transaction_Amount")
    )
    .sort(
        "Total_Transaction_Amount",
        descending=True
    )
)

print("\n===== TOP CUSTOMERS =====")
print(customer_summary.head(10))

#  MONTHLY ANALYSIS 
monthly_summary = (
    transactions
    .with_columns(
        pl.col("Transaction_Date")
        .dt.strftime("%Y-%m")
        .alias("Month")
    )
    .group_by("Month")
    .agg(
        pl.len().alias("Transaction_Count"),

        pl.col("Amount")
        .sum()
        .alias("Total_Amount"),

        pl.col("Amount")
        .mean()
        .alias("Average_Amount")
    )
    .sort("Month")
)

print("\n===== MONTHLY ANALYSIS =====")
print(monthly_summary)

#  MERGE WITH CUSTOMERS 
transaction_customer = transactions.join(
    customers,
    on="Customer_ID",
    how="left"
)

print("\n===== TRANSACTIONS + CUSTOMERS =====")
print(transaction_customer.head())

#  MERGE WITH ACCOUNTS 
banking_data = transaction_customer.join(accounts,on="Customer_ID",how="left")

print("\n===== COMPLETE BANKING DATA =====")
print(banking_data.head())

print("\n===== COMPLETE DATA SHAPE =====")
print(banking_data.shape)

#  ACCOUNT TYPE ANALYSIS 
account_type_summary = (
    banking_data
    .group_by("Account_Type")
    .agg(
        pl.col("Customer_ID")
        .n_unique()
        .alias("Customer_Count"),

        pl.len()
        .alias("Transaction_Count"),

        pl.col("Amount")
        .sum()
        .alias("Total_Amount"),

        pl.col("Amount")
        .mean()
        .alias("Average_Transaction")
    )
    .sort("Total_Amount",descending=True)
)

print("\n===== ACCOUNT TYPE ANALYSIS =====")
print(account_type_summary)

#  SUSPICIOUS TRANSACTIONS 
average_amount = transactions["Amount"].mean()

std_amount = transactions["Amount"].std()

suspicious_limit = average_amount + (
    2 * std_amount
)

print("\n===== SUSPICIOUS TRANSACTIONS =====")
print("Average Amount:",round(average_amount, 2))
print("Standard Deviation:",round(std_amount, 2))
print("Suspicious Limit:",round(suspicious_limit, 2))

suspicious_transactions = (
    banking_data
    .filter(pl.col("Amount") > suspicious_limit).sort("Amount",descending=True)
)

print("\n===== TOP SUSPICIOUS TRANSACTIONS =====")
print(
    suspicious_transactions.select([
        "Transaction_ID",
        "Customer_ID",
        "Name",
        "Amount",
        "Transaction_Type",
        "Transaction_Date"
    ]).head(10)
)

print("\n===== NUMBER OF SUSPICIOUS TRANSACTIONS =====")

print(suspicious_transactions.height)

#  RUNNING TRANSACTION TOTAL 
daily_summary = (
    transactions
    .group_by("Transaction_Date")
    .agg(
        pl.col("Amount")
        .sum()
        .alias("Daily_Amount")
    )
    .sort("Transaction_Date")
)

daily_summary = daily_summary.with_columns(pl.col("Daily_Amount").cum_sum().alias("Running_Total"))
print("\n===== DAILY TRANSACTION SUMMARY =====")
print(daily_summary)

#  LAZY API 
lazy_transactions = pl.scan_csv(
    "data/transactions.csv"
)

lazy_result = (
    lazy_transactions.
    with_columns(pl.col("Transaction_Date").str.to_date())

    .filter(pl.col("Amount") > 10000)

    .group_by("Transaction_Type")

    .agg(
        pl.len()
        .alias("Large_Transaction_Count"),
        pl.col("Amount")
        .sum()
        .alias("Large_Transaction_Amount"))
        .sort("Large_Transaction_Amount",descending=True)
)

print("\n===== LAZY QUERY PLAN =====")
print(lazy_result.explain())
final_lazy_result = lazy_result.collect()
print("\n===== LAZY RESULT =====")
print(final_lazy_result)

#  EXPORT 
banking_data.write_csv(
    "output/polars_banking_analysis.csv"
)

banking_data.write_parquet(
    "output/polars_banking_analysis.parquet"
)

print("\n===== EXPORT COMPLETE =====")

print(
    "CSV and Parquet files saved successfully!"
)