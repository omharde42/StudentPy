# Class 12 Python Notes: Reliable Programs and Data

These topics connect Python programs to files and databases and introduce
techniques used in larger applications. Work through the examples in this
folder and check each example's input, output, and failure cases.

## 1. Exceptions and validation

An exception reports a problem during execution. Handle only exceptions you
can respond to meaningfully; broad `except:` blocks can hide bugs.

```python
try:
    age = int(input("Age: "))
except ValueError:
    print("Enter a whole number.")
else:
    print("Age:", age)
```

The `try` block contains the operation that may fail. An `except` block names
the error to handle. `else` runs only if no exception occurred, and `finally`
runs whether or not an exception occurred (useful for cleanup). Raise
`ValueError` when a function receives an invalid value according to its
contract.

Validate at the program boundary, then keep internal functions' expected
input clear. See [student validation](Exception-Handling/student_validation.py).

### Try these 5

1. Convert user input to an integer and print a clear message if it is not numeric.
2. Validate that a score is between 0 and 100 inclusive; test both boundaries.
3. Raise `ValueError` in a function when a deposit amount is zero or negative.
4. Use `else` for successful conversion and `finally` to print a cleanup message.
5. Catch a missing-file error specifically and tell the user which file could not be opened.

## 2. Text, CSV, and binary files

Use `with open(path, mode, encoding="utf-8")` for text files. Stream one line
at a time for large inputs. A CSV file is structured tabular text; use Python's
`csv` module rather than splitting on commas, because quoted values can contain
commas and newlines.

```python
import csv

with open("students.csv", newline="", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        print(row["name"])
```

Binary files store bytes, not human-readable text. `pickle` can serialize
Python objects for trusted local data, but **never unpickle untrusted input**:
loading a malicious pickle can execute code. For portable data exchange,
prefer well-defined formats such as CSV or JSON when appropriate.

Examples: [text file](File-Handling/count_file_vowels.py),
[CSV](File-Handling/csv_student_filter.py), and
[pickle](File-Handling/pickle_student_records.py).

### Try these 5

1. Write and read a UTF-8 text file containing names with non-English characters.
2. Use `csv.DictReader` to print the names of students whose score exceeds a threshold.
3. Write rows containing commas in a field and verify the CSV module quotes them correctly.
4. Process a large text file one line at a time and count matching lines.
5. Explain why loading a pickle file from an unknown source is unsafe; choose JSON for simple portable records.

## 3. Stacks and queues

A stack is **last in, first out** (LIFO): the latest item added is removed
first. A Python list's `.append()` and `.pop()` at the end make a useful stack.

A queue is **first in, first out** (FIFO): the earliest item added is removed
first. Repeated `list.pop(0)` shifts the remaining items and is inefficient
for a growing queue; use `collections.deque` and `popleft()` in applications.

Choose the structure from the order the task requires, not just because it is
familiar. See [stack](Data-Structures/stack.py) and
[queue](Data-Structures/queue.py).

Example using a queue efficiently:

```python
from collections import deque

tasks = deque(["email", "backup"])
tasks.append("report")
print(tasks.popleft())  # email: the oldest task leaves first
```

### Try these 5

1. Push three values on a stack and show the order in which they are popped.
2. Use a stack to reverse a short word.
3. Use a queue to process three tasks in the same order they arrived.
4. Use a stack to check whether a string of brackets is balanced.
5. Compare removing the first item from a list with `deque.popleft()` for a queue.

## 4. SQLite and SQL from Python

SQLite is a lightweight relational database available through Python's
built-in `sqlite3` module. Tables contain rows; columns have defined meanings.
SQL commands commonly fall into these groups:

- `CREATE TABLE`: define a table and its constraints.
- `INSERT`: add rows.
- `SELECT`: read rows; `WHERE` filters, `ORDER BY` sorts, and aggregate
  functions such as `COUNT` summarize.
- `UPDATE` and `DELETE`: modify or remove rows.
- `JOIN`: combine related rows from multiple tables.

Use placeholders for values. Never build a query by joining user input into
SQL text.

```python
import sqlite3

with sqlite3.connect("school.db") as connection:
    connection.execute(
        "INSERT INTO students (name, score) VALUES (?, ?)",
        ("Asha", 92),
    )
```

The `?` placeholders keep values separate from SQL syntax and help prevent
SQL injection. A database context manager commits a successful transaction and
rolls it back if an exception occurs. Constraints (such as `PRIMARY KEY`,
`NOT NULL`, and `UNIQUE`) protect data integrity even if application code has
a bug.

Examples: [constraints](SQL-Python/sqlite_constraints.py),
[parameterized CRUD](SQL-Python/parameterized_crud.py),
[joins and aggregation](SQL-Python/queries_and_joins.py),
[student results](SQL-Python/student_results.py), and
[inventory](SQL-Python/inventory_database.py).

### Try these 5

1. Create a table with a primary key and a `NOT NULL` column; try inserting an invalid row.
2. Insert two students with placeholders, then select students above a score threshold.
3. Update a student's score and delete a selected student using parameterized SQL.
4. Create students and results tables with a foreign key, then join them to show names and scores.
5. Group results by student and calculate each student's average using an aggregate query.

## 5. Classes and object-oriented basics

A class defines a kind of object: data (attributes) and behavior (methods)
that belong together. An object is an instance of a class. `__init__` sets up
new instances; `self` refers to the current instance.

```python
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive.")
        self.balance += amount
```

Use a class when multiple related objects need their own state and behavior.
For a small one-off calculation, a function is usually simpler. Encapsulation
means providing clear operations around state; it does not automatically make
data private in Python. See the [bank account project](Projects/bank_account.py).

### Try these 5

1. Create a `Book` class with a title and author, then make two different instances.
2. Add a method that returns a formatted description of a book.
3. Add a `withdraw` method to `BankAccount` that rejects invalid amounts and overdrafts.
4. Add a method that transfers money between two accounts while preserving total balance.
5. Explain when a function is simpler than a class by implementing the same tiny calculation both ways.

## 6. Problem decomposition and complexity

Before coding a larger problem:

1. Restate the goal and define the input/output.
2. Identify constraints and edge cases.
3. Break work into functions with clear responsibilities.
4. Choose data structures that match the required operations.
5. Test small examples, boundary values, and invalid input.
6. Estimate time and memory as the input grows.

Prefer a simple correct solution first. Optimize after identifying a real
bottleneck and preserving tests. See [Bonus Python challenges](../Bonus-Python/NOTES.md)
for common interview and contest patterns.

Example: before writing a grade-report program, define its input (score rows),
output (summary), validation rules, empty-file behavior, and whether records
must fit in memory. Those constraints guide the choice of loops, dictionaries,
file streaming, and database storage.

### Try these 5

1. Break a student grade report into at least three functions and state each function's job.
2. Write input, output, and three edge cases for a library book checkout program.
3. Choose between a list, set, dictionary, and queue for four different application needs and explain each choice.
4. Estimate the time complexity of processing each row in a file once and storing one count per distinct word.
5. Design a test table for the bank account project with valid, boundary, and rejected transactions.

## Practice path

1. **Beginner:** Validate a score as an integer in an allowed range; report
   invalid input clearly.
2. **Intermediate:** Read a CSV of students and calculate the average score,
   skipping or reporting malformed rows explicitly.
3. **Intermediate:** Use a queue to process tasks in arrival order.
4. **Challenge:** Create two related SQLite tables, add a foreign key, and
   write a parameterized query that aggregates results by student.
5. **Challenge:** Extend the bank account program with withdrawals that
   reject overdrafts, and test deposits and withdrawals at the boundaries.

## Continue learning

Use the [repository home page](../README.md) to navigate all class notes and
examples. Python's official tutorial is a useful reference after you have
worked through the beginner path: <https://docs.python.org/3/tutorial/>.

## 20 additional question examples

Try these class-level questions after reviewing the topics above. Each has a separate runnable Python file and matching notes page.

See the [20-question index](Practice-Questions/README.md).
