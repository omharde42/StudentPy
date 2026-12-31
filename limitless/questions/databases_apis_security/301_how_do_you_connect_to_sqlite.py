"""Question 301: How do you connect to SQLite?

Level: Standard
Topic: Databases, APIs, Security, and Delivery
Matching explanation: limitless/notes/databases_apis_security/301_how_do_you_connect_to_sqlite.md

Run this example and explain its output.
"""

import sqlite3
c = sqlite3.connect(":memory:")
c.execute("CREATE TABLE item (name TEXT)")
c.execute("INSERT INTO item VALUES (?)", ("pen",))
print(c.execute("SELECT name FROM item").fetchone()[0])
c.close()
