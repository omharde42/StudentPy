"""Question: A Python search page lets a user sort SQL results by a chosen column. How do you keep the sort safe?

Solution: The example below shows one safe, practical approach.

Explanation: SQL placeholders protect values, but they do not normally stand for column names. Map the user choice to a fixed allowlist of column names, reject anything else, and still bind search values with placeholders.

Why useful: This combines safe SQL with dynamic query needs. It shows why query values and SQL structure need different handling.
"""

import sqlite3

def search_people(connection, name_prefix, sort_by, descending=False):
    columns = {"name": "name", "age": "age"}
    column = columns.get(sort_by)
    if column is None:
        raise ValueError("unsupported sort field")
    direction = "DESC" if descending else "ASC"
    query = (
        "SELECT name, age FROM people WHERE name LIKE ? "
        f"ORDER BY {column} {direction}"
    )
    return connection.execute(query, (name_prefix + "%",)).fetchall()

with sqlite3.connect(":memory:") as db:
    db.execute("CREATE TABLE people (name TEXT, age INTEGER)")
    db.executemany("INSERT INTO people VALUES (?, ?)", [("Ana", 22), ("Bo", 19)])
    print(search_people(db, "", "age"))
