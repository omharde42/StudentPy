"""Question: What is a dataclass?

Solution: `dataclasses.dataclass` generates common methods such as
`__init__` and `__repr__` for classes that primarily store data.

```python
from dataclasses import dataclass

@dataclass
class Coordinate:
    x: float
    y: float
```

Explanation: Dataclasses reduce boilerplate. They are mutable by default;
`@dataclass(frozen=True)` creates instances whose fields cannot be reassigned.

Why useful: This standard-library feature keeps simple data models
readable and consistent.
"""
from dataclasses import dataclass

@dataclass
class Coordinate:
    x: float
    y: float
