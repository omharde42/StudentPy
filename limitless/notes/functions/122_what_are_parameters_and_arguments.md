# Question 122: What are parameters and arguments?

**Level:** Standard
**Topic:** Functions, Scope, and Reuse

## Explanation

Functions package behavior behind parameters and return values. Prefer explicit parameters, small functions, and immutable defaults. Python resolves names across local, enclosing, global, and built-in scopes.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/functions/122_what_are_parameters_and_arguments.py) contains this runnable example:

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
