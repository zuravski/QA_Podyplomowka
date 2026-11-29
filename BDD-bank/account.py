class InsufficientFunds(Exception):
    """Raised when an account has insufficient funds for a transaction."""
    pass

class Account:
    def __init__(self, balance):
        self.balance = balance

    def withdraw(self, amount):
        self.balance -= amount

