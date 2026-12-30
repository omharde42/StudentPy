"""Question: Remove duplicates while preserving order

Solution:

```python
def unique_in_order(values):
    seen = set()
    result = []
    for value in values:
        if value not in seen:
            seen.add(value)
            result.append(value)
    return result

print(unique_in_order([3, 1, 3, 2, 1]))  # [3, 1, 2]
```

Explanation: The set gives average `O(1)` membership checks while the
result list retains first-seen order. Overall expected time is `O(n)` and
space is `O(n)`. Items must be hashable.

Why useful: It demonstrates how to combine a set's fast lookup with a
list's ordered output.
"""
def unique_in_order(values):
    seen = set()
    result = []
    for value in values:
        if value not in seen:
            seen.add(value)
            result.append(value)
    return result

print(unique_in_order([3, 1, 3, 2, 1]))  # [3, 1, 2]
