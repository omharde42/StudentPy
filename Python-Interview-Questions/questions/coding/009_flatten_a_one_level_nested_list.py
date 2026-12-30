"""Question: Flatten a one-level nested list

Solution:

```python
def flatten_once(groups):
    return [item for group in groups for item in group]

print(flatten_once([[1, 2], [], [3]]))  # [1, 2, 3]
```

Explanation: The nested comprehension iterates through each inner
collection and then each item. It flattens one level only; recursively
nested structures need a recursive or iterative traversal.

Why useful: It tests comprehension fluency and the ability to clarify
the shape of input data before choosing an algorithm.
"""
def flatten_once(groups):
    return [item for group in groups for item in group]

print(flatten_once([[1, 2], [], [3]]))  # [1, 2, 3]
