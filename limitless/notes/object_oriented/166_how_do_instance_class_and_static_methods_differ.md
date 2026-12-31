# Question 166: How do instance, class, and static methods differ?

**Level:** Standard
**Topic:** Classes and Object-Oriented Python

## Explanation

A class defines behavior and data shared by instances. Prefer composition when appropriate; properties can enforce invariants and dataclasses reduce boilerplate for data-centric objects.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/object_oriented/166_how_do_instance_class_and_static_methods_differ.py) contains this runnable example:

```python
from dataclasses import dataclass
@dataclass
class Point:
    x: int
    y: int
print(Point(2, 3))
```

**Output:**

```text
Point(x=2, y=3)
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
