"""Question: What is the difference between `==` and `is`?

Solution: `==` compares values; `is` checks whether two references point
to the same object.

```python
first = [1, 2]
second = [1, 2]
print(first == second)  # True: same contents
print(first is second)  # False: separate objects
```

Explanation: Use `is` for identity checks, especially `value is None`.
Use `==` for ordinary value comparisons.

Why useful: Confusing value equality with object identity can lead to
subtle conditional and caching bugs.
"""
first = [1, 2]
second = [1, 2]
print(first == second)  # True: same contents
print(first is second)  # False: separate objects
