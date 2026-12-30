"""Question: How can Python move money between two SQL accounts without leaving a partial transfer?

Solution: The example below shows one safe, practical approach.

Explanation: Use one database transaction for both updates. Check the balance before changing either account. If an error happens, roll the transaction back so the two accounts cannot get out of sync.

Why useful: Real financial updates must be all-or-nothing. This example tests transactions, validation, and keeping stored data consistent.
"""

import sqlite3

def transfer(connection, sender, receiver, amount):
    if amount <= 0:
        raise ValueError("amount must be positive")
    with connection:
        row = connection.execute(
            "SELECT balance FROM accounts WHERE id = ?", (sender,)
        ).fetchone()
        if row is None or row[0] < amount:
            raise ValueError("sender has insufficient funds")
        connection.execute(
            "UPDATE accounts SET balance = balance - ? WHERE id = ?",
            (amount, sender),
        )
        connection.execute(
            "UPDATE accounts SET balance = balance + ? WHERE id = ?",
            (amount, receiver),
        )

with sqlite3.connect(":memory:") as db:
    db.execute("CREATE TABLE accounts (id INTEGER PRIMARY KEY, balance INTEGER)")
    db.executemany("INSERT INTO accounts VALUES (?, ?)", [(1, 100), (2, 20)])
    transfer(db, 1, 2, 30)
    print(db.execute("SELECT * FROM accounts ORDER BY id").fetchall())
