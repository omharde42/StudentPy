"""Question: Count character frequencies in a string

Solution:

```python
from collections import Counter

def character_counts(text):
    return Counter(text)

print(character_counts("banana"))  # Counter({'a': 3, 'n': 2, 'b': 1})
```

Explanation: `Counter` is a dictionary-like standard-library tool that
counts hashable items in one pass. Time is `O(n)`; space is `O(k)` for `k`
distinct characters.

Why useful: Frequency maps are a reusable pattern for anagrams, duplicate
detection, and data summaries.
"""
from collections import Counter

def character_counts(text):
    return Counter(text)

print(character_counts("banana"))  # Counter({'a': 3, 'n': 2, 'b': 1})
