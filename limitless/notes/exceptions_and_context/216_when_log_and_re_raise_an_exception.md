# Question 216: When log and re-raise an exception?

**Level:** Advanced
**Topic:** Exceptions and Context Managers

## Explanation

Catch only errors you can handle, preserve useful context, and release resources with with-statements. Custom exceptions distinguish domain failures; unexpected errors should remain visible.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/exceptions_and_context/216_when_log_and_re_raise_an_exception.py) contains this runnable example:

```python
from contextlib import contextmanager
@contextmanager
def managed():
    print("open")
    try: yield "resource"
    finally: print("close")
with managed() as item: print(item)
```

**Output:**

```text
open
resource
close
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
