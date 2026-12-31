# Question 271: How do you read a traceback?

**Level:** Important
**Topic:** Testing, Debugging, and Code Quality

## Explanation

Tests make behavior repeatable and catch regressions. Isolate dependencies where useful, test edge cases, and make failures observable through useful exceptions and logs instead of scattered print calls.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/testing_and_quality/271_how_do_you_read_a_traceback.py) contains this runnable example:

```python
import logging
logging.basicConfig(level=logging.WARNING)
logging.warning("low disk space")
```

**Output:**

```text
WARNING:root:low disk space
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
