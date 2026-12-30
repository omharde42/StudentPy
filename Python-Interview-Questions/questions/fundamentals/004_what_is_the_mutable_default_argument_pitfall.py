"""Question: What is the mutable default argument pitfall?

Solution: Default values are evaluated once when the function is defined,
so a mutable default is shared between calls. Use `None` and create a fresh
object inside the function.

```python
def add_item(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items
```

Explanation: The list is created for each call that does not supply
`items`, instead of being retained as function state.

Why useful: This is a frequent Python interview question and a common
source of unexpected state leaking between requests.
"""
def add_item(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items
