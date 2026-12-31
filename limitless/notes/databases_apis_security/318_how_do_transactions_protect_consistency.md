# Question 318: How do transactions protect consistency?

**Level:** Advanced
**Topic:** Databases, APIs, Security, and Delivery

## Explanation

Use parameterized SQL, validate external input, set network timeouts, keep secrets out of source, and use safe standard-library tools for subprocesses, serialization, and paths.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/databases_apis_security/318_how_do_transactions_protect_consistency.py) contains this runnable example:

```python
from urllib.parse import urlparse
print(urlparse("https://example.com/a").hostname)
```

**Output:**

```text
example.com
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
