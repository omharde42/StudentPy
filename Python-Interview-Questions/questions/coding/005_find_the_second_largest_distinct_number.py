"""Question: Find the second-largest distinct number

Solution:

```python
def second_largest(values):
    largest = second = None
    for value in values:
        if value == largest or value == second:
            continue
        if largest is None or value > largest:
            second, largest = largest, value
        elif second is None or value > second:
            second = value
    if second is None:
        raise ValueError("Need at least two distinct values")
    return second

print(second_largest([4, 9, 9, 2]))  # 4
```

Explanation: One pass keeps the two greatest distinct values. It handles
negative numbers and duplicates; time is `O(n)` and extra space is `O(1)`.

Why useful: It tests edge-case handling and the ability to improve on
sorting the entire list.
"""
def second_largest(values):
    largest = second = None
    for value in values:
        if value == largest or value == second:
            continue
        if largest is None or value > largest:
            second, largest = largest, value
        elif second is None or value > second:
            second = value
    if second is None:
        raise ValueError("Need at least two distinct values")
    return second

print(second_largest([4, 9, 9, 2]))  # 4
