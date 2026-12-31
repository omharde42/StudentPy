"""Question 313: How do you prevent path traversal?

Level: Important
Topic: Databases, APIs, Security, and Delivery
Matching explanation: limitless/notes/databases_apis_security/313_how_do_you_prevent_path_traversal.md

Run this example and explain its output.
"""

import sqlite3
c = sqlite3.connect(":memory:")
c.execute("CREATE TABLE item (name TEXT)")
c.execute("INSERT INTO item VALUES (?)", ("pen",))
print(c.execute("SELECT name FROM item").fetchone()[0])
c.close()
