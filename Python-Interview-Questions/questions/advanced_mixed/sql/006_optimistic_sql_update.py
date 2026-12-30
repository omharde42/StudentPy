"""Question: How can Python avoid overwriting a database change made by another user after a record was loaded?

Solution: The example below shows one safe, practical approach.

Explanation: Keep a version number with each row. Update the row only when its saved version still matches the database version, then check whether exactly one row changed.

Why useful: This is optimistic concurrency control. It prevents quiet lost updates without locking a row for the full editing session.
"""

import sqlite3

def update_title(connection, record_id, old_version, new_title):
    cursor = connection.execute(
        "UPDATE documents SET title = ?, version = version + 1 "
        "WHERE id = ? AND version = ?",
        (new_title, record_id, old_version),
    )
    if cursor.rowcount != 1:
        raise RuntimeError("record changed or was removed; reload before saving")

with sqlite3.connect(":memory:") as db:
    db.execute("CREATE TABLE documents (id INTEGER PRIMARY KEY, title TEXT, version INTEGER)")
    db.execute("INSERT INTO documents VALUES (1, 'Draft', 0)")
    update_title(db, 1, 0, "Reviewed")
    print(db.execute("SELECT title, version FROM documents").fetchone())
