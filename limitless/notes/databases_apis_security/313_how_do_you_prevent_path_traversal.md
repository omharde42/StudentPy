# Question 313: How do you prevent path traversal?

**Level:** Important
**Topic:** Databases, APIs, Security, and Delivery

## Explanation

Use parameterized SQL, validate external input, set network timeouts, keep secrets out of source, and use safe standard-library tools for subprocesses, serialization, and paths.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/databases_apis_security/313_how_do_you_prevent_path_traversal.py) contains this runnable example:

```python
import sqlite3
c = sqlite3.connect(":memory:")
c.execute("CREATE TABLE item (name TEXT)")
c.execute("INSERT INTO item VALUES (?)", ("pen",))
print(c.execute("SELECT name FROM item").fetchone()[0])
c.close()
```

**Output:**

```text
pen
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
