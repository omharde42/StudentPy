"""Question: What are `__str__` and `__repr__`?

Solution: `__str__` provides a user-friendly string; `__repr__` aims to
provide an unambiguous developer-facing representation.

```python
class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __repr__(self):
        return f"Point({self.x}, {self.y})"
```

Explanation: `print(point)` prefers `__str__`; interactive displays and
`repr(point)` use `__repr__`. If `__str__` is absent, Python can fall back to
`__repr__`.

Why useful: Helpful representations improve debugging, logs, and the
developer experience of a library.
"""
class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __repr__(self):
        return f"Point({self.x}, {self.y})"
