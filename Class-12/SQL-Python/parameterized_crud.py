"""
Problem Statement: Demonstrate INSERT, SELECT, UPDATE, and DELETE operations
with parameterized SQL statements.
Class & Topic: Class 12 | SQL with Python - CRUD
Difficulty: Intermediate
Concepts Used: sqlite3, CRUD, placeholders, constraints, transactions
"""

import sqlite3


def main():
    with sqlite3.connect(":memory:") as connection:
        connection.execute(
            """
            CREATE TABLE students (
                roll_number INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                marks REAL NOT NULL CHECK (marks BETWEEN 0 AND 100)
            )
            """
        )

        # Beginner INSERT: pass values separately so SQLite treats them as data.
        connection.execute(
            "INSERT INTO students (roll_number, name, marks) VALUES (?, ?, ?)",
            (1, "Mina", 76),
        )
        connection.execute(
            "INSERT INTO students (roll_number, name, marks) VALUES (?, ?, ?)",
            (2, "Dev", 91),
        )

        print("After INSERT:")
        print(connection.execute("SELECT * FROM students ORDER BY roll_number").fetchall())

        connection.execute(
            "UPDATE students SET marks = ? WHERE roll_number = ?",
            (82, 1),
        )
        print("After UPDATE:")
        print(connection.execute(
            "SELECT * FROM students WHERE roll_number = ?", (1,)
        ).fetchone())

        connection.execute("DELETE FROM students WHERE roll_number = ?", (2,))
        print("After DELETE:")
        print(connection.execute("SELECT * FROM students").fetchall())


if __name__ == "__main__":
    main()

"""
Sample Input:
No keyboard input; the example records are inserted by the script.

Sample Output:
After INSERT:
[(1, 'Mina', 76.0), (2, 'Dev', 91.0)]
After UPDATE:
(1, 'Mina', 82.0)
After DELETE:
[(1, 'Mina', 82.0)]
"""
