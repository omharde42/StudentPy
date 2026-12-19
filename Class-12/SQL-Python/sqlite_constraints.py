"""
Problem Statement: Connect to a zero-setup SQLite database and create a table
that demonstrates PRIMARY KEY, NOT NULL, UNIQUE, and CHECK constraints.
Class & Topic: Class 12 | SQL with Python - SQLite Setup and Constraints
Difficulty: Beginner
Concepts Used: sqlite3, CREATE TABLE, constraints, parameterized INSERT
"""

import sqlite3


def main():
    # :memory: gives every student a clean database without installing a server.
    with sqlite3.connect(":memory:") as connection:
        connection.execute(
            """
            CREATE TABLE students (
                roll_number INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                email TEXT UNIQUE,
                marks REAL NOT NULL CHECK (marks BETWEEN 0 AND 100)
            )
            """
        )

        # Question marks are SQLite placeholders; values are not joined into SQL.
        connection.execute(
            "INSERT INTO students (roll_number, name, email, marks) "
            "VALUES (?, ?, ?, ?)",
            (101, "Asha", "asha@example.test", 88.5),
        )
        for row in connection.execute(
            "SELECT roll_number, name, email, marks FROM students"
        ):
            print(row)

    # With mysql.connector, connect using mysql.connector.connect(...), then
    # use cursor.execute("... VALUES (%s, %s, %s, %s)", values) instead.


if __name__ == "__main__":
    main()

"""
Sample Input:
No keyboard input; the example student record is inserted by the script.

Sample Output:
(101, 'Asha', 'asha@example.test', 88.5)
"""
