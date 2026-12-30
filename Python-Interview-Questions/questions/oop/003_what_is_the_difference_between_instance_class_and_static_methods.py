"""Question: What is the difference between instance, class, and static methods?

Solution: An instance method receives `self`; a class method receives
`cls` and is marked with `@classmethod`; a static method receives neither
automatically and is marked with `@staticmethod`.

```python
class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    @classmethod
    def from_fahrenheit(cls, degrees):
        return cls((degrees - 32) * 5 / 9)

    @staticmethod
    def is_valid(value):
        return isinstance(value, (int, float))
```

Explanation: The class method is an alternate constructor that respects
subclasses. The static method is a related utility that needs no object or
class state.

Why useful: Picking the correct method type clarifies whether behavior
belongs to an instance, its class, or neither.
"""
class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    @classmethod
    def from_fahrenheit(cls, degrees):
        return cls((degrees - 32) * 5 / 9)

    @staticmethod
    def is_valid(value):
        return isinstance(value, (int, float))
