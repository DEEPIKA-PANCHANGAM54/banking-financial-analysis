class Bank:

    def __init__(self, bank_name):
        self.bank_name = bank_name
        self.customers = []
        self.accounts = []
        self.transactions = []

    def add_customer(self, customer):
        self.customers.append(customer)
        print("Customer added successfully")

    def add_account(self, account):
        self.accounts.append(account)
        print("Account added successfully")

    def process_transaction(self, transaction):

        for account in self.accounts:

            if account.account_number == transaction.account_num:

                if transaction.transaction_type == "Deposit":
                    success = account.deposit(transaction.amount)

                elif transaction.transaction_type == "Withdraw":
                    success = account.withdraw(transaction.amount)

                else:
                    print("Invalid transaction type")
                    return

                if success:
                    self.transactions.append(transaction)

                return

        print("Account not found")

    def display_customers(self):
        print("==== Customers ====")

        for customer in self.customers:
            customer.display()

    def display_accounts(self):
        print("==== Accounts ====")

        for account in self.accounts:
            account.display()

    def display_transactions(self):
        print("==== Transactions ====")

        for transaction in self.transactions:
            transaction.display()

    def display_account_benefits(self):

        print("==== Account Benefits ====")

        for account in self.accounts:

            print(
                account.account_number,
                "→",
                account.calculate_benefit()
            )