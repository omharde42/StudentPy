"""Question: Find two indices whose values add to a target

Solution:

```python
def two_sum(values, target):
    earlier = {}
    for index, value in enumerate(values):
        needed = target - value
        if needed in earlier:
            return earlier[needed], index
        earlier[value] = index
    return None

print(two_sum([2, 7, 11, 15], 9))  # (0, 1)
```

Explanation: At each position, the dictionary checks whether the needed
complement appeared earlier. Expected time is `O(n)` and space is `O(n)`.

Why useful: This classic question shows how a hash map can reduce a
quadratic pair search to a one-pass solution.
"""
def two_sum(values, target):
    earlier = {}
    for index, value in enumerate(values):
        needed = target - value
        if needed in earlier:
            return earlier[needed], index
        earlier[value] = index
    return None

print(two_sum([2, 7, 11, 15], 9))  # (0, 1)
