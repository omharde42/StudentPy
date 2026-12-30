"""Question: How can a Python program insert thousands of SQL rows without sending one insert request per row?

Solution: The example below shows one safe, practical approach.

Explanation: Use the database driver’s batch operation, such as SQLite’s `executemany`. It sends a sequence of parameter sets through one prepared statement. For very large batches, choose a reasonable batch size and commit intentionally.

Why useful: Batching reduces repeated database work and is a common performance improvement for imports.
"""

import sqlite3

def save_scores(connection, rows):
    connection.executemany(
        "INSERT INTO scores (student, score) VALUES (?, ?)", rows
    )

with sqlite3.connect(":memory:") as db:
    db.execute("CREATE TABLE scores (student TEXT, score INTEGER)")
    save_scores(db, [("Ari", 88), ("Mina", 95)])
    print(db.execute("SELECT COUNT(*) FROM scores").fetchone()[0])
