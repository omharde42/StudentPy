# Question 163: How does __init__ initialize an object?

**Level:** Standard
**Topic:** Classes and Object-Oriented Python

## Explanation

A class defines behavior and data shared by instances. Prefer composition when appropriate; properties can enforce invariants and dataclasses reduce boilerplate for data-centric objects.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/object_oriented/163_how_does_init_initialize_an_object.py) contains this runnable example:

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
