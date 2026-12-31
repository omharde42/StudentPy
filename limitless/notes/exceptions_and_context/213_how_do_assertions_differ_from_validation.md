# Question 213: How do assertions differ from validation?

**Level:** Important
**Topic:** Exceptions and Context Managers

## Explanation

Catch only errors you can handle, preserve useful context, and release resources with with-statements. Custom exceptions distinguish domain failures; unexpected errors should remain visible.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/exceptions_and_context/213_how_do_assertions_differ_from_validation.py) contains this runnable example:

```python
try:
    n = int("12")
except ValueError:
    n = 0
print(n)
```

**Output:**

```text
12
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
