# Question 304: What is an HTTP request and response?

**Level:** Standard
**Topic:** Databases, APIs, Security, and Delivery

## Explanation

Use parameterized SQL, validate external input, set network timeouts, keep secrets out of source, and use safe standard-library tools for subprocesses, serialization, and paths.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/databases_apis_security/304_what_is_an_http_request_and_response.py) contains this runnable example:

```python
from pathlib import Path
base = Path("/safe/root").resolve()
candidate = (base / "report.txt").resolve()
print(candidate.is_relative_to(base))
```

**Output:**

```text
True
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
