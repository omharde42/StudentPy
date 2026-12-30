"""Question: Return the first non-repeating character

Solution:

```python
from collections import Counter

def first_unique(text):
    counts = Counter(text)
    for character in text:
        if counts[character] == 1:
            return character
    return None

print(first_unique("swiss"))  # w
```

Explanation: The first pass counts characters; the second pass preserves
input order and returns the first count of one. Time is `O(n)` and space is
`O(k)`.

Why useful: It checks whether you can combine a frequency map with an
order-sensitive requirement.
"""
from collections import Counter

def first_unique(text):
    counts = Counter(text)
    for character in text:
        if counts[character] == 1:
            return character
    return None

print(first_unique("swiss"))  # w
