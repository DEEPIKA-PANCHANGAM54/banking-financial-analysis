import sqlite3

#  DATABASE CONNECTION 
connection = sqlite3.connect("database/banking.db")
cursor = connection.cursor()

#  BASIC STATISTICS 
cursor.execute("""
SELECT COUNT(*)
FROM customers
""")

total_customers = cursor.fetchone()[0]

print("===== TOTAL CUSTOMERS =====")
print(total_customers)

cursor.execute("""
SELECT COUNT(*)
FROM accounts
""")

total_accounts = cursor.fetchone()[0]

print("\n===== TOTAL ACCOUNTS =====")
print(total_accounts)

cursor.execute("""
SELECT COUNT(*)
FROM transactions
""")

total_transactions = cursor.fetchone()[0]

print("\n===== TOTAL TRANSACTIONS =====")
print(total_transactions)

cursor.execute("""
SELECT SUM(amount)
FROM transactions
""")

total_amount = cursor.fetchone()[0]

print("\n===== TOTAL TRANSACTION AMOUNT =====")
print(round(total_amount, 2))

cursor.execute("""
SELECT AVG(amount)
FROM transactions
""")

average_amount = cursor.fetchone()[0]

print("\n===== AVERAGE TRANSACTION AMOUNT =====")
print(round(average_amount, 2))

#  TRANSACTION TYPE ANALYSIS 
cursor.execute("""
SELECT
    transaction_type,
    COUNT(*) AS transaction_count,
    SUM(amount) AS total_amount,
    AVG(amount) AS average_amount
FROM transactions
GROUP BY transaction_type
ORDER BY total_amount DESC
""")

transaction_types = cursor.fetchall()

print("\n===== TRANSACTION TYPE ANALYSIS =====")

for row in transaction_types:
    print(row)

#  ACCOUNT TYPE ANALYSIS 
cursor.execute("""
SELECT
    account_type,
    COUNT(*) AS account_count,
    SUM(balance) AS total_balance,
    AVG(balance) AS average_balance
FROM accounts
GROUP BY account_type
ORDER BY total_balance DESC
""")

account_types = cursor.fetchall()

print("\n===== ACCOUNT TYPE ANALYSIS =====")

for row in account_types:
    print(row)

#  LARGE TRANSACTIONS 
cursor.execute("""
SELECT
    transaction_id,
    account_number,
    transaction_type,
    amount,
    transaction_date
FROM transactions
WHERE amount > 40000
ORDER BY amount DESC
LIMIT 10
""")

large_transactions = cursor.fetchall()

print("\n===== LARGE TRANSACTIONS =====")

for row in large_transactions:
    print(row)

#  CUSTOMER TRANSACTION ANALYSIS 
cursor.execute("""
SELECT
    c.customer_id,
    c.name,
    COUNT(t.transaction_id) AS transaction_count,
    SUM(t.amount) AS total_amount,
    AVG(t.amount) AS average_amount
FROM customers c
JOIN transactions t
    ON c.customer_id = (
        SELECT a.customer_id
        FROM accounts a
        WHERE a.account_number = t.account_number
    )
GROUP BY c.customer_id, c.name
ORDER BY total_amount DESC
LIMIT 10
""")

top_customers = cursor.fetchall()

print("\n===== TOP CUSTOMERS =====")

for row in top_customers:
    print(row)

#  CUSTOMER + ACCOUNT + TRANSACTION 
cursor.execute("""
SELECT
    c.customer_id,
    c.name,
    a.account_number,
    a.account_type,
    t.transaction_id,
    t.transaction_type,
    t.amount,
    t.transaction_date
FROM customers c
JOIN accounts a
    ON c.customer_id = a.customer_id
JOIN transactions t
    ON a.account_number = t.account_number
LIMIT 10
""")

banking_records = cursor.fetchall()

print("\n===== COMPLETE BANKING RECORDS =====")

for row in banking_records:
    print(row)

#  HIGHEST TRANSACTION 
cursor.execute("""
SELECT
    transaction_id,
    account_number,
    transaction_type,
    amount
FROM transactions
ORDER BY amount DESC
LIMIT 1
""")

highest_transaction = cursor.fetchone()

print("\n===== HIGHEST TRANSACTION =====")
print(highest_transaction)

#  LOWEST TRANSACTION 
cursor.execute("""
SELECT
    transaction_id,
    account_number,
    transaction_type,
    amount
FROM transactions
ORDER BY amount ASC
LIMIT 1
""")

lowest_transaction = cursor.fetchone()

print("\n===== LOWEST TRANSACTION =====")
print(lowest_transaction)

#  CLOSE CONNECTION 
connection.close()

print("\n===== SQL ANALYSIS COMPLETED =====")