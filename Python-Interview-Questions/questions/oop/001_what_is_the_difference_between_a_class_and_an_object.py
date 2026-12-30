"""Question: What is the difference between a class and an object?

Solution: A class defines a type's data and behavior; an object is a
particular instance of that class.

```python
class Student:
    def __init__(self, name):
        self.name = name

student = Student("Ari")
```

Explanation: `Student` defines how student objects are constructed and
what data they hold. `student` is one object with its own `name`.

Why useful: Classes are a common way to model entities with related state
and behavior.
"""
class Student:
    def __init__(self, name):
        self.name = name

student = Student("Ari")
