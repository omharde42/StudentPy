"""Question: What is the difference between a list and a tuple?

Solution: Both are ordered collections. A list is mutable, so its contents
can be changed; a tuple is immutable, so its structure cannot be changed after
creation.

```python
colors = ["red", "blue"]
colors.append("green")
point = (4, 7)
```

Explanation: Use a list for a collection that changes. Use a tuple for a
fixed group of values, such as coordinates. A tuple can be used as a
dictionary key when all of its items are hashable.

Why useful: Choosing the right collection communicates intent and avoids
accidental changes to fixed data.
"""
colors = ["red", "blue"]
colors.append("green")
point = (4, 7)
