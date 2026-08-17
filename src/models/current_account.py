from models.account import Account


class CurrentAccount(Account):

    def __init__(
        self,
        account_number,
        customer_id,
        balance=0,
        minimum_balance=1000
    ):
        super().__init__(
            account_number,
            customer_id,
            "Current",
            balance
        )

        self.minimum_balance = minimum_balance

    def calculate_benefit(self):

        if self.balance >= self.minimum_balance:
            return "Minimum balance maintained"

        return "Minimum balance not maintained"