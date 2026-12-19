"""
Problem Statement: Build a menu-driven bank account simulator that accepts
deposits, allows withdrawals, and displays the current balance.
Class & Topic: Class 12 | Python Project - Bank Account
Difficulty: Complex
Concepts Used: Functions, Decimal, input validation, conditionals, menus
"""

from decimal import Decimal, InvalidOperation


def read_amount(prompt):
    """Return a positive amount rounded to cents, or None for invalid input."""
    try:
        amount = Decimal(input(prompt).strip())
        if not amount.is_finite() or amount <= 0:
            return None
        return amount.quantize(Decimal("0.01"))
    except InvalidOperation:
        return None


def main():
    balance = Decimal("0.00")
    while True:
        print("\n1. Deposit  2. Withdraw  3. Balance  4. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            amount = read_amount("Deposit amount: ")
            if amount is None:
                print("Enter a valid amount greater than zero.")
            else:
                balance += amount
                print(f"New balance: ${balance:.2f}")
        elif choice == "2":
            amount = read_amount("Withdrawal amount: ")
            if amount is None:
                print("Enter a valid amount greater than zero.")
            elif amount > balance:
                print("Insufficient funds.")
            else:
                balance -= amount
                print(f"New balance: ${balance:.2f}")
        elif choice == "3":
            print(f"Current balance: ${balance:.2f}")
        elif choice == "4":
            print("Thank you for using the account simulator.")
            break
        else:
            print("Choose a number from 1 to 4.")


if __name__ == "__main__":
    main()

"""
Sample Input:
1
25.50
2
10
3
4

Sample Output:
New balance: $25.50
New balance: $15.50
Current balance: $15.50
"""
