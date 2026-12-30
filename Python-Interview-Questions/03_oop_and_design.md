# Object-Oriented Python — 10 Questions

## 1. What is the difference between a class and an object?

**Solution:** A class defines a type's data and behavior; an object is a
particular instance of that class.

```python
class Student:
    def __init__(self, name):
        self.name = name

student = Student("Ari")
```

**Explanation:** `Student` defines how student objects are constructed and
what data they hold. `student` is one object with its own `name`.

**Why useful:** Classes are a common way to model entities with related state
and behavior.

## 2. What is the purpose of `self`?

**Solution:** `self` is the conventional name for the instance passed as the
first argument to an instance method.

**Explanation:** `self.name` accesses data on that particular object. It is
not a reserved word, but using the convention makes code understandable.

**Why useful:** Understanding `self` helps explain how instance methods read
and update per-object state.

## 3. What is the difference between instance, class, and static methods?

**Solution:** An instance method receives `self`; a class method receives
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

**Explanation:** The class method is an alternate constructor that respects
subclasses. The static method is a related utility that needs no object or
class state.

**Why useful:** Picking the correct method type clarifies whether behavior
belongs to an instance, its class, or neither.

## 4. What is inheritance, and when should it be used?

**Solution:** Inheritance lets a subclass extend or specialize a base class.
Use it when the subclass truly is a kind of the base class and can honor its
expected behavior.

**Explanation:** In Python, `super()` delegates to the next class in the
method resolution order. Favor composition when an object merely uses
another object rather than being a specialized form of it.

**Why useful:** Interviewers look for appropriate reuse without brittle or
overly deep class hierarchies.

## 5. What is polymorphism?

**Solution:** Polymorphism means different objects can support the same
operation through a shared interface, without the caller needing to know
their exact concrete type.

```python
def total_area(shapes):
    return sum(shape.area() for shape in shapes)
```

**Explanation:** Any object in `shapes` that provides a compatible `area()`
method can work. Python often uses this duck-typing style.

**Why useful:** It enables extensible code where new implementations can be
added without rewriting the code that uses the interface.

## 6. What are `__str__` and `__repr__`?

**Solution:** `__str__` provides a user-friendly string; `__repr__` aims to
provide an unambiguous developer-facing representation.

```python
class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __repr__(self):
        return f"Point({self.x}, {self.y})"
```

**Explanation:** `print(point)` prefers `__str__`; interactive displays and
`repr(point)` use `__repr__`. If `__str__` is absent, Python can fall back to
`__repr__`.

**Why useful:** Helpful representations improve debugging, logs, and the
developer experience of a library.

## 7. What is a property?

**Solution:** A property exposes a method-backed attribute using attribute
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

**Explanation:** Callers use `product.price`, while the setter enforces the
invariant. A property is useful when attribute access is simple but requires
validation or computed behavior.

**Why useful:** It allows an API to grow behavior without changing how
callers access an attribute.

## 8. What is a dataclass?

**Solution:** `dataclasses.dataclass` generates common methods such as
`__init__` and `__repr__` for classes that primarily store data.

```python
from dataclasses import dataclass

@dataclass
class Coordinate:
    x: float
    y: float
```

**Explanation:** Dataclasses reduce boilerplate. They are mutable by default;
`@dataclass(frozen=True)` creates instances whose fields cannot be reassigned.

**Why useful:** This standard-library feature keeps simple data models
readable and consistent.

## 9. What is composition?

**Solution:** Composition builds an object from other objects that it
contains or delegates work to.

```python
class EmailNotifier:
    def send(self, message):
        print(f"Sending: {message}")

class OrderService:
    def __init__(self, notifier):
        self.notifier = notifier

    def complete(self):
        self.notifier.send("Order completed")
```

**Explanation:** `OrderService` can use different notifier implementations
without inheriting from them. This also makes test doubles easy to inject.

**Why useful:** Composition supports flexible designs and reduces coupling
between application components.

## 10. What are type hints, and do they enforce types at runtime?

**Solution:** Type hints document the expected types of parameters,
attributes, and return values. Python does not normally enforce them at
runtime.

```python
def greet(name: str) -> str:
    return f"Hello, {name}"
```

**Explanation:** Editors and static-analysis tools can use annotations to
find mistakes before execution. Runtime validation requires explicit code
or a validation library.

**Why useful:** Type hints improve readability, editor support, and
maintainability in larger codebases.
