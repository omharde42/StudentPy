# Question 176: What is multiple inheritance and MRO?

**Level:** Advanced
**Topic:** Classes and Object-Oriented Python

## Explanation

A class defines behavior and data shared by instances. Prefer composition when appropriate; properties can enforce invariants and dataclasses reduce boilerplate for data-centric objects.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/object_oriented/176_what_is_multiple_inheritance_and_mro.py) contains this runnable example:

```python
class Animal:
    def speak(self): return "sound"
class Cat(Animal):
    def speak(self): return "meow"
print(Cat().speak())
```

**Output:**

```text
meow
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
