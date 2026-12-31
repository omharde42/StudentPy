# Question 214: How should invalid arguments be reported?

**Level:** Important
**Topic:** Exceptions and Context Managers

## Explanation

Catch only errors you can handle, preserve useful context, and release resources with with-statements. Custom exceptions distinguish domain failures; unexpected errors should remain visible.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/exceptions_and_context/214_how_should_invalid_arguments_be_reported.py) contains this runnable example:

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
