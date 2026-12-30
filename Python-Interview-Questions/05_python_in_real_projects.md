# Python in Real Projects — 10 Questions

## 1. How do you safely use Python with SQL?

**Solution:** Pass values separately with parameter placeholders rather than
building a query by joining strings.

```python
import sqlite3

with sqlite3.connect(":memory:") as connection:
    connection.execute("CREATE TABLE users (name TEXT)")
    connection.execute("INSERT INTO users (name) VALUES (?)", ("Ari",))
    rows = connection.execute(
        "SELECT name FROM users WHERE name = ?", ("Ari",)
    ).fetchall()
```

**Explanation:** Placeholders keep data separate from SQL syntax and help
prevent SQL injection. Placeholder syntax depends on the database driver.

**Why useful:** Most applications store and retrieve data; parameterized
queries are a fundamental correctness and security practice.

## 2. What is a REST API, and how can Python call one?

**Solution:** A REST-style API exposes resources over HTTP using methods
such as `GET` and `POST`. Python's standard library can make a simple request.

```python
from urllib.request import urlopen
import json

def fetch_json(url):
    with urlopen(url, timeout=10) as response:
        return json.load(response)
```

**Explanation:** A real client should also handle expected HTTP/network
errors, respect the API's authentication and rate limits, and validate the
response shape. Never place private credentials in source code.

**Why useful:** Integrations with external services are common, and the
question checks understanding of HTTP, JSON, timeouts, and failures.

## 3. How do you write a basic unit test?

**Solution:** A unit test checks one small behavior against an expected
result. Python includes `unittest`.

```python
import unittest

def add(left, right):
    return left + right

class AddTests(unittest.TestCase):
    def test_adds_two_numbers(self):
        self.assertEqual(add(2, 3), 5)

if __name__ == "__main__":
    unittest.main()
```

**Explanation:** Tests should be repeatable and isolated. Include normal
cases and meaningful edge cases; avoid depending on live services in a unit
test.

**Why useful:** Automated tests catch regressions and give teams confidence
to change code.

## 4. What is mocking, and when should it be used?

**Solution:** Mocking replaces a dependency with a controlled test double so
the test can focus on the code being tested.

```python
from unittest.mock import Mock

notifier = Mock()
notifier.send("Order placed")
notifier.send.assert_called_once_with("Order placed")
```

**Explanation:** Mock external boundaries such as email, a clock, or a
network client when isolation is important. Do not mock every internal
function; tests that mirror implementation details become brittle.

**Why useful:** Mocking enables fast, deterministic tests without contacting
external systems or causing real side effects.

## 5. What is the difference between logging and `print`?

**Solution:** `print` writes text directly, usually for simple interactive
output. The `logging` module supports severity levels, timestamps, formatting,
and configurable destinations.

```python
import logging

logging.basicConfig(level=logging.INFO)
logging.info("Import completed")
```

**Explanation:** Applications can filter or route logs without changing each
call site. Avoid logging passwords, tokens, or other sensitive values.

**Why useful:** Logs help developers diagnose production issues while
keeping operational output manageable.

## 6. When should you use `async`/`await`?

**Solution:** Use asynchronous functions for workloads with many concurrent
I/O waits when the libraries involved support asynchronous operations.

```python
import asyncio

async def main():
    await asyncio.sleep(0.1)
    return "done"

print(asyncio.run(main()))
```

**Explanation:** `await` gives the event loop a chance to run other tasks
while one task waits. It does not automatically make CPU-bound work faster;
blocking calls inside an async function can stall the event loop.

**Why useful:** It helps serve many network connections efficiently when
using an async-capable framework or client.

## 7. When are threads and processes useful?

**Solution:** Threads are often useful for I/O-bound work; processes can
execute CPU-bound Python work in parallel across cores.

**Explanation:** Threads share memory, so coordination and race conditions
need attention. Processes have separate memory and additional communication
cost. Measure the actual workload before choosing.

**Why useful:** This tests practical concurrency knowledge and awareness of
the GIL and coordination costs.

## 8. How do you process CSV data in Python?

**Solution:** Use the standard-library `csv` module and open text files with
`newline=""`.

```python
import csv

def read_students(path):
    with open(path, newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))
```

**Explanation:** `DictReader` maps column names to values, which are strings
by default. Convert and validate fields such as marks or ages before using
them. For very large files, iterate over the reader instead of returning a
list.

**Why useful:** CSV is a widely used interchange format, and the example
demonstrates resource safety, parsing, and validation.

## 9. Why use a virtual environment and a dependency file?

**Solution:** A virtual environment isolates a project's installed packages
from other projects. A dependency file records what is needed to reproduce
the environment.

```bash
python -m venv .venv
python -m pip install -r requirements.txt
```

**Explanation:** Separate environments reduce version conflicts. For
reliable deployments, projects should document and appropriately pin
dependencies according to their packaging approach.

**Why useful:** Reproducible environments make development, collaboration,
and deployment more dependable.

## 10. How should secrets and configuration be handled?

**Solution:** Keep environment-specific configuration outside source code.
Load credentials from an environment variable or an approved secret manager,
and do not commit them.

```python
import os

api_key = os.environ["SERVICE_API_KEY"]
```

**Explanation:** Using `os.environ[...]` fails visibly if the required value
is missing. In production, use the platform's secret-management facilities,
restrict access, and rotate exposed credentials.

**Why useful:** Separating secrets from code reduces the risk of accidental
exposure and makes the same application configurable across environments.
