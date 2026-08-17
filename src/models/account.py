from abc import ABC, abstractmethod


class Account(ABC):

    def __init__(self, account_number, customer_id, account_type, balance=0):
        self.account_number = account_number
        self.customer_id = customer_id
        self.account_type = account_type
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):

        if amount <= 0:
            print("Deposit amount must be greater than 0")
            return False

        self.__balance += amount

        print("Amount deposited:", amount)
        print("Current balance:", self.__balance)

        return True

    def withdraw(self, amount):

        if amount <= 0:
            print("Withdrawal amount must be greater than 0")
            return False

        if amount > self.__balance:
            print("Insufficient balance")
            return False

        self.__balance -= amount

        print("Amount withdrawn:", amount)
        print("Current balance:", self.__balance)

        return True

    @abstractmethod
    def calculate_benefit(self):
        pass

    def display(self):
        print("Account Number:", self.account_number)
        print("Customer ID:", self.customer_id)
        print("Account Type:", self.account_type)
        print("Balance:", self.__balance)

    def __str__(self):
        return f"{self.account_number} - {self.account_type}"