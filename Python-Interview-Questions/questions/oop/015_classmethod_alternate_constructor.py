"""Question: Create an alternate class constructor from a comma-separated point.

Solution: See the implementation below.
Explanation: A class method parses the input and calls `cls`, so subclasses can inherit the factory.
Why useful: It tests the difference between instance, class, and static methods.
"""

class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y

    @classmethod
    def from_text(cls, text):
        x, y = (float(part) for part in text.split(","))
        return cls(x, y)

point = Point.from_text("2.5,4")
print(point.x, point.y)
