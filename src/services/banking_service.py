class BankingService:

    def __init__(self, bank):
        self.bank = bank

    def add_customer(self, customer):
        self.bank.add_customer(customer)

    def add_account(self, account):
        self.bank.add_account(account)

    def process_transaction(self, transaction):
        self.bank.process_transaction(transaction)

    def get_account(self, account_number):

        for account in self.bank.accounts:
            if account.account_number == account_number:
                return account

        return None

    def get_customer(self, customer_id):

        for customer in self.bank.customers:
            if customer.customer_id == customer_id:
                return customer

        return None

    def get_transaction_count(self):
        return len(self.bank.transactions)