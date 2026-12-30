"""Question: How can you find whether a list contains a duplicate?

Solution:

```python
def has_duplicate(values):
    seen = set()
    for value in values:
        if value in seen:
            return True
        seen.add(value)
    return False
```

Explanation: The set tracks values already visited. Expected time is
`O(n)` and extra space is `O(n)`; a sort-based approach can use less
additional memory depending on whether modifying the input is allowed.

Why useful: It tests membership lookup and your ability to discuss
time/space trade-offs.
"""
def has_duplicate(values):
    seen = set()
    for value in values:
        if value in seen:
            return True
        seen.add(value)
    return False
