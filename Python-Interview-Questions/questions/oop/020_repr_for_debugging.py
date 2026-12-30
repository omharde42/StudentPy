"""Question: Provide a useful developer representation for a two-dimensional point.

Solution: See the implementation below.
Explanation: Implement `__repr__` with the class name and field values.
Why useful: Good representations make test failures and interactive debugging easier.
"""

class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __repr__(self):
        return f"Point(x={self.x!r}, y={self.y!r})"

print(repr(Point(2, 5)))
