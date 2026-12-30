"""Question: Use Python and SQL to show every department with its average salary, including departments that have no employees.

Solution: The example below shows one safe, practical approach.

Explanation: Use LEFT JOIN so departments without matching employees remain in the result. AVG ignores NULL values; COALESCE can provide a clear value for an empty department.

Why useful: This tests joins and aggregation, which are common when reporting from relational data.
"""

import sqlite3

def department_averages(connection):
    query = """
        SELECT d.name, COALESCE(AVG(e.salary), 0) AS average_salary
        FROM departments AS d
        LEFT JOIN employees AS e ON e.department_id = d.id
        GROUP BY d.id, d.name
        ORDER BY d.name
    """
    return connection.execute(query).fetchall()

with sqlite3.connect(":memory:") as db:
    db.executescript("CREATE TABLE departments(id INTEGER, name TEXT); CREATE TABLE employees(department_id INTEGER, salary REAL);")
    db.executemany("INSERT INTO departments VALUES (?, ?)", [(1, "Design"), (2, "Support")])
    db.execute("INSERT INTO employees VALUES (?, ?)", (1, 50000))
    print(department_averages(db))
