"""Question 309: Where should API keys be kept?

Level: Important
Topic: Databases, APIs, Security, and Delivery
Matching explanation: limitless/notes/databases_apis_security/309_where_should_api_keys_be_kept.md

Run this example and explain its output.
"""

import sqlite3
c = sqlite3.connect(":memory:")
c.execute("CREATE TABLE item (name TEXT)")
c.execute("INSERT INTO item VALUES (?)", ("pen",))
print(c.execute("SELECT name FROM item").fetchone()[0])
c.close()
