# Question 131: How does global affect name binding?

**Level:** Important
**Topic:** Functions, Scope, and Reuse

## Explanation

Functions package behavior behind parameters and return values. Prefer explicit parameters, small functions, and immutable defaults. Python resolves names across local, enclosing, global, and built-in scopes.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/functions/131_how_does_global_affect_name_binding.py) contains this runnable example:

```python
def collect(*items, **options):
    return items, options
print(collect(1, 2, mode="fast"))
```

**Output:**

```text
((1, 2), {'mode': 'fast'})
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
