"""Question: Reverse a string without using slicing

Solution:

```python
def reverse_text(text):
    characters = []
    for character in text:
        characters.append(character)
    characters.reverse()
    return "".join(characters)

print(reverse_text("python"))  # nohtyp
```

Explanation: The loop copies characters into a list, which is reversed
in place; `join` builds the resulting string. Time is `O(n)` and extra space
is `O(n)`.

Why useful: It tests iteration, string immutability, and basic complexity
analysis.
"""
def reverse_text(text):
    characters = []
    for character in text:
        characters.append(character)
    characters.reverse()
    return "".join(characters)

print(reverse_text("python"))  # nohtyp
