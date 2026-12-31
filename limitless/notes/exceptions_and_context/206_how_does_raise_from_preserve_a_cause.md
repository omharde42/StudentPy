# Question 206: How does raise from preserve a cause?

**Level:** Standard
**Topic:** Exceptions and Context Managers

## Explanation

Catch only errors you can handle, preserve useful context, and release resources with with-statements. Custom exceptions distinguish domain failures; unexpected errors should remain visible.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/exceptions_and_context/206_how_does_raise_from_preserve_a_cause.py) contains this runnable example:

```python
try:
    result = 10 / 2
except ZeroDivisionError:
    result = None
else:
    result = round(result, 1)
print(result)
```

**Output:**

```text
5.0
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
