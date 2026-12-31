# Question 272: What information does logging provide?

**Level:** Important
**Topic:** Testing, Debugging, and Code Quality

## Explanation

Tests make behavior repeatable and catch regressions. Isolate dependencies where useful, test edge cases, and make failures observable through useful exceptions and logs instead of scattered print calls.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/testing_and_quality/272_what_information_does_logging_provide.py) contains this runnable example:

```python
from unittest.mock import Mock
f = Mock(return_value={"ok": True})
print(f()["ok"], f.call_count)
```

**Output:**

```text
True 1
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
