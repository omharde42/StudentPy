"""Question: Insert and query a record using SQLite without constructing SQL from user values.

Solution: See the implementation below.
Explanation: Use placeholders and pass values in a separate tuple; the connection context commits or rolls back the transaction.
Why useful: It demonstrates safe database access and transaction-friendly resource handling.
"""

import sqlite3

def find_user(name):
    with sqlite3.connect(":memory:") as connection:
        connection.execute("CREATE TABLE users (name TEXT)")
        connection.execute("INSERT INTO users VALUES (?)", (name,))
        return connection.execute("SELECT name FROM users WHERE name = ?", (name,)).fetchone()

print(find_user("Mina"))
