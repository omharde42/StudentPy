"""Question: How do you safely use Python with SQL?

Solution: Pass values separately with parameter placeholders rather than
building a query by joining strings.

```python
import sqlite3

with sqlite3.connect(":memory:") as connection:
    connection.execute("CREATE TABLE users (name TEXT)")
    connection.execute("INSERT INTO users (name) VALUES (?)", ("Ari",))
    rows = connection.execute(
        "SELECT name FROM users WHERE name = ?", ("Ari",)
    ).fetchall()
```

Explanation: Placeholders keep data separate from SQL syntax and help
prevent SQL injection. Placeholder syntax depends on the database driver.

Why useful: Most applications store and retrieve data; parameterized
queries are a fundamental correctness and security practice.
"""
import sqlite3

with sqlite3.connect(":memory:") as connection:
    connection.execute("CREATE TABLE users (name TEXT)")
    connection.execute("INSERT INTO users (name) VALUES (?)", ("Ari",))
    rows = connection.execute(
        "SELECT name FROM users WHERE name = ?", ("Ari",)
    ).fetchall()
