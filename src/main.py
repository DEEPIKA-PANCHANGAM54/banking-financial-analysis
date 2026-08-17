from models.customer import Customer
from models.savings_account import SavingsAccount
from models.current_account import CurrentAccount
from models.transaction import Transaction
from models.bank import Bank
from services.banking_service import BankingService

#  CREATE BANK 
bank = Bank("SBI Bank")
banking_service = BankingService(bank)

#  CREATE CUSTOMERS 

customer1 = Customer(101,"Deepika","deepika@gmail.com","9347908395")

customer2 = Customer(102,"Rahul","rahul@gmail.com","9876543210")

# ==================== CREATE ACCOUNTS ====================

account1 = SavingsAccount("ACC01",101,5000)

account2 = CurrentAccount("ACC02",102,10000)

# ==================== ADD CUSTOMERS ====================

banking_service.add_customer(customer1)
banking_service.add_customer(customer2)

# ==================== ADD ACCOUNTS ====================

banking_service.add_account(account1)
banking_service.add_account(account2)

# ==================== CREATE TRANSACTIONS ====================

transaction1 = Transaction("TXN01","ACC01","Deposit",2000,"2026-08-17")

transaction2 = Transaction("TXN02","ACC01","Withdraw",1000,"2026-08-17")

transaction3 = Transaction("TXN03","ACC02","Deposit",3000,"2026-08-17")

transaction4 = Transaction("TXN04","ACC02","Withdraw",2000,"2026-08-17")

# ==================== PROCESS TRANSACTIONS ====================

banking_service.process_transaction(transaction1)
banking_service.process_transaction(transaction2)
banking_service.process_transaction(transaction3)
banking_service.process_transaction(transaction4)

# ==================== DISPLAY DATA ====================

bank.display_customers()

bank.display_accounts()

bank.display_transactions()

# ==================== SERVICE METHODS ====================

print("==== SERVICE INFORMATION ====")

account = banking_service.get_account("ACC01")

if account:
    print("ACC01 Balance:", account.balance)

customer = banking_service.get_customer(101)

if customer:
    print("Customer Found:", customer)

print(
    "Total Transactions:",
    banking_service.get_transaction_count()
)

#  ACCOUNT BENEFITS 
bank.display_account_benefits()

#  TRANSACTION COUNT 

print(
    "Total Transactions Created:",
    Transaction.transaction_count
)

#  STATIC METHOD 

print(
    "Valid Email:",
    Customer.validate_email("deepika@gmail.com")
)