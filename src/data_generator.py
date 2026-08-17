import numpy as np
import pandas as pd

# Number of customers
number_of_customers = 1000

# Generate customer IDs
customer_ids = np.arange(1001, 1001 + number_of_customers)

# Generate random account balances
balances = np.random.randint(
    1000,
    100000,
    number_of_customers
)

print("Customer IDs:")
print(customer_ids[:10])

print("\nAccount Balances:")
print(balances[:10])

print("\nNumber of Customers:", len(customer_ids))

# Number of transactions
number_of_transactions = 10000

# Generate transaction IDs
transaction_ids = np.arange(
    1,
    number_of_transactions + 1
)

# Randomly select customer IDs
transaction_customers = np.random.choice(
    customer_ids,
    number_of_transactions
)

# Generate transaction amounts
transaction_amounts = np.round(
    np.random.uniform(100, 50000, number_of_transactions),
    2
)

# Generate transaction types
transaction_types = np.random.choice(
    ["Deposit", "Withdraw", "Transfer", "Payment"],
    number_of_transactions
)

print("\nTransaction IDs:")
print(transaction_ids[:10])

print("\nTransaction Customers:")
print(transaction_customers[:10])

print("\nTransaction Amounts:")
print(transaction_amounts[:10])

print("\nTransaction Types:")
print(transaction_types[:10])

print("\nNumber of Transactions:", len(transaction_ids))

# Generate random transaction dates
transaction_dates = np.random.choice(
    np.arange(
        np.datetime64("2025-01-01"),
        np.datetime64("2026-01-01")
    ),
    number_of_transactions
)

print("\nTransaction Dates:")
print(transaction_dates[:10])

# Create transaction DataFrame
transactions_df = pd.DataFrame({
    "Transaction_ID": transaction_ids,
    "Customer_ID": transaction_customers,
    "Amount": transaction_amounts,
    "Transaction_Type": transaction_types,
    "Transaction_Date": transaction_dates
})

print("\n===== TRANSACTION DATA =====")
print(transactions_df.head())

print("\n===== SHAPE =====")
print(transactions_df.shape)

print("\n===== COLUMNS =====")
print(transactions_df.columns)

# Save transaction data
transactions_df.to_csv(
    "data/transactions.csv",
    index=False
)

print("\nTransaction data saved successfully!")

# Generate customer names
first_names = np.array([
    "Deepika", "Rahul", "Sneha", "Kiran", "Abbu",
    "Priya", "Arjun", "Anjali", "Ravi", "Meena"
])

customer_names = np.random.choice(
    first_names,
    number_of_customers
)


# Generate customer emails
customer_emails = np.array([
    f"customer{i}@gmail.com"
    for i in customer_ids
])

# Generate customer phone numbers
customer_phones = np.array([
    f"9{np.random.randint(100000000, 999999999)}"
    for _ in range(number_of_customers)
])

# Create customer DataFrame
customers_df = pd.DataFrame({
    "Customer_ID": customer_ids,
    "Name": customer_names,
    "Email": customer_emails,
    "Phone": customer_phones
})

print("\n===== CUSTOMER DATA =====")
print(customers_df.head())

print("\n===== CUSTOMER SHAPE =====")
print(customers_df.shape)

# Save customer data
customers_df.to_csv(
    "data/customers.csv",
    index=False
)

print("\nCustomer data saved successfully!")

# Generate account numbers
account_numbers = np.array([
    f"ACC{i}"
    for i in customer_ids
])


# Generate account types
account_types = np.random.choice(
    ["Savings", "Current"],
    number_of_customers
)


# Generate account balances
account_balances = np.round(
    np.random.uniform(1000, 100000, number_of_customers),
    2
)


# Create account DataFrame
accounts_df = pd.DataFrame({
    "Account_Number": account_numbers,
    "Customer_ID": customer_ids,
    "Account_Type": account_types,
    "Balance": account_balances
})


print("\n===== ACCOUNT DATA =====")
print(accounts_df.head())

print("\n===== ACCOUNT SHAPE =====")
print(accounts_df.shape)


# Save account data
accounts_df.to_csv(
    "data/accounts.csv",
    index=False
)

print("\nAccount data saved successfully!")