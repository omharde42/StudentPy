# Question 169: How does super() support inheritance?

**Level:** Important
**Topic:** Classes and Object-Oriented Python

## Explanation

A class defines behavior and data shared by instances. Prefer composition when appropriate; properties can enforce invariants and dataclasses reduce boilerplate for data-centric objects.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/object_oriented/169_how_does_super_support_inheritance.py) contains this runnable example:

```python
class Dog:
    def __init__(self, name): self.name = name
print(Dog("Pip").name)
```

**Output:**

```text
Pip
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
