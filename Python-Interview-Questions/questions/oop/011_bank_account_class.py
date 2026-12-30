"""Question: Design a bank account that prevents overdrafts.

Solution: See the implementation below.
Explanation: Encapsulate the balance and validate deposits and withdrawals before changing it.
Why useful: It tests class state, invariants, and behavior-oriented methods.
"""

class BankAccount:
    def __init__(self, balance=0):
        if balance < 0:
            raise ValueError("initial balance cannot be negative")
        self._balance = balance

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self._balance += amount

    def withdraw(self, amount):
        if amount <= 0 or amount > self._balance:
            raise ValueError("invalid withdrawal")
        self._balance -= amount

account = BankAccount(20)
account.deposit(5)
print(account.balance)
