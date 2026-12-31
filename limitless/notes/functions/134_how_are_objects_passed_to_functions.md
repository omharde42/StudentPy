# Question 134: How are objects passed to functions?

**Level:** Important
**Topic:** Functions, Scope, and Reuse

## Explanation

Functions package behavior behind parameters and return values. Prefer explicit parameters, small functions, and immutable defaults. Python resolves names across local, enclosing, global, and built-in scopes.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/functions/134_how_are_objects_passed_to_functions.py) contains this runnable example:

```python
def add(a, b=0):
    return a + b
print(add(4), add(4, 3))
```

**Output:**

```text
4 7
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
