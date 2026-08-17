class Transaction:

    transaction_count = 0

    def __init__(
        self,
        transaction_id,
        account_num,
        transaction_type,
        amount,
        date
    ):
        self.transaction_id = transaction_id
        self.account_num = account_num
        self.transaction_type = transaction_type
        self.amount = amount
        self.date = date

        Transaction.transaction_count += 1

    def display(self):
        print("Transaction ID:", self.transaction_id)
        print("Account Number:", self.account_num)
        print("Transaction Type:", self.transaction_type)
        print("Amount:", self.amount)
        print("Date:", self.date)

    def __str__(self):
        return f"{self.transaction_id} - {self.transaction_type} - {self.amount}"