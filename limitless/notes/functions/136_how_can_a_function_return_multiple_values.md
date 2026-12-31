# Question 136: How can a function return multiple values?

**Level:** Advanced
**Topic:** Functions, Scope, and Reuse

## Explanation

Functions package behavior behind parameters and return values. Prefer explicit parameters, small functions, and immutable defaults. Python resolves names across local, enclosing, global, and built-in scopes.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/functions/136_how_can_a_function_return_multiple_values.py) contains this runnable example:

```python
def factorial(n):
    return 1 if n < 2 else n * factorial(n - 1)
print(factorial(5))
```

**Output:**

```text
120
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
