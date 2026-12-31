# Question 129: What returns when a function has no return?

**Level:** Important
**Topic:** Functions, Scope, and Reuse

## Explanation

Functions package behavior behind parameters and return values. Prefer explicit parameters, small functions, and immutable defaults. Python resolves names across local, enclosing, global, and built-in scopes.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/functions/129_what_returns_when_a_function_has_no_return.py) contains this runnable example:

```python
def greet(name):
    return f"Hello, {name}"
print(greet("Kai"))
```

**Output:**

```text
Hello, Kai
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
