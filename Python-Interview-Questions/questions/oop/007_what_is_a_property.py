"""Question: What is a property?

Solution: A property exposes a method-backed attribute using attribute
syntax. The `@property` decorator can validate or compute a value.

```python
class Product:
    def __init__(self, price):
        self.price = price

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError("price cannot be negative")
        self._price = value
```

Explanation: Callers use `product.price`, while the setter enforces the
invariant. A property is useful when attribute access is simple but requires
validation or computed behavior.

Why useful: It allows an API to grow behavior without changing how
callers access an attribute.
"""
class Product:
    def __init__(self, price):
        self.price = price

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError("price cannot be negative")
        self._price = value
