# Question 273: Why use logging instead of print in applications?

**Level:** Important
**Topic:** Testing, Debugging, and Code Quality

## Explanation

Tests make behavior repeatable and catch regressions. Isolate dependencies where useful, test edge cases, and make failures observable through useful exceptions and logs instead of scattered print calls.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/testing_and_quality/273_why_use_logging_instead_of_print_in_applications.py) contains this runnable example:

```python
def add(a, b): return a + b
assert add(2, 3) == 5
print("passed")
```

**Output:**

```text
passed
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
