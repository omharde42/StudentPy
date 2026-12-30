"""Question: What is polymorphism?

Solution: Polymorphism means different objects can support the same
operation through a shared interface, without the caller needing to know
their exact concrete type.

```python
def total_area(shapes):
    return sum(shape.area() for shape in shapes)
```

Explanation: Any object in `shapes` that provides a compatible `area()`
method can work. Python often uses this duck-typing style.

Why useful: It enables extensible code where new implementations can be
added without rewriting the code that uses the interface.
"""
def total_area(shapes):
    return sum(shape.area() for shape in shapes)
