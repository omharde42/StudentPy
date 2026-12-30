"""Question: How do you fetch SQL results one page at a time without records jumping between pages?

Solution: The example below shows one safe, practical approach.

Explanation: Use a deterministic ORDER BY with a unique tie-breaker, then bind LIMIT and OFFSET values. If the dataset changes frequently, keyset pagination (requesting rows after the last seen key) is usually more stable than a large OFFSET.

Why useful: Pagination appears in APIs and dashboards. Stable ordering prevents duplicates or missing rows when sort values tie.
"""

import sqlite3

def page_of_people(connection, page, page_size):
    if page < 1 or page_size < 1:
        raise ValueError("page and page_size must be positive")
    offset = (page - 1) * page_size
    return connection.execute(
        "SELECT id, name FROM people ORDER BY name, id LIMIT ? OFFSET ?",
        (page_size, offset),
    ).fetchall()

with sqlite3.connect(":memory:") as db:
    db.execute("CREATE TABLE people (id INTEGER PRIMARY KEY, name TEXT)")
    db.executemany("INSERT INTO people (name) VALUES (?)", [("Lee",), ("Lee",), ("Sam",)])
    print(page_of_people(db, 1, 2))
