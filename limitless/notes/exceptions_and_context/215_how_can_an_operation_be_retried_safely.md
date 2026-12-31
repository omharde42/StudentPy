# Question 215: How can an operation be retried safely?

**Level:** Important
**Topic:** Exceptions and Context Managers

## Explanation

Catch only errors you can handle, preserve useful context, and release resources with with-statements. Custom exceptions distinguish domain failures; unexpected errors should remain visible.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/exceptions_and_context/215_how_can_an_operation_be_retried_safely.py) contains this runnable example:

```python
try:
    int("x")
except ValueError as error:
    print(type(error).__name__)
```

**Output:**

```text
ValueError
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
