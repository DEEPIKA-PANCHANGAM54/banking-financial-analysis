from models.account import Account


class SavingsAccount(Account):

    def __init__(
        self,
        account_number,
        customer_id,
        balance=0,
        interest_rate=4
    ):
        super().__init__(
            account_number,
            customer_id,
            "Savings",
            balance
        )

        self.interest_rate = interest_rate

    def calculate_benefit(self):
        return self.balance * self.interest_rate / 100