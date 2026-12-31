# Question 179: How should objects compare for equality?

**Level:** Advanced
**Topic:** Classes and Object-Oriented Python

## Explanation

A class defines behavior and data shared by instances. Prefer composition when appropriate; properties can enforce invariants and dataclasses reduce boilerplate for data-centric objects.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/object_oriented/179_how_should_objects_compare_for_equality.py) contains this runnable example:

```python
class Temp:
    def __init__(self, c): self.c = c
    @property
    def f(self): return self.c * 9 / 5 + 32
print(Temp(0).f)
```

**Output:**

```text
32.0
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
