# Question 279: What makes a test deterministic?

**Level:** Advanced
**Topic:** Testing, Debugging, and Code Quality

## Explanation

Tests make behavior repeatable and catch regressions. Isolate dependencies where useful, test edge cases, and make failures observable through useful exceptions and logs instead of scattered print calls.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/testing_and_quality/279_what_makes_a_test_deterministic.py) contains this runnable example:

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
