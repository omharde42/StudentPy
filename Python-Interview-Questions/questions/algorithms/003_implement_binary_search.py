"""Question: Implement binary search

Solution:

```python
def binary_search(values, target):
    low, high = 0, len(values)
    while low < high:
        middle = (low + high) // 2
        if values[middle] < target:
            low = middle + 1
        else:
            high = middle
    if low < len(values) and values[low] == target:
        return low
    return -1

print(binary_search([1, 3, 5, 7], 5))  # 2
```

Explanation: This lower-bound variant halves the search interval each
iteration, then checks whether the target exists. Input must be sorted.
Time is `O(log n)` and extra space is `O(1)`.

Why useful: Binary search is efficient, but a carefully maintained
interval prevents common off-by-one errors.
"""
def binary_search(values, target):
    low, high = 0, len(values)
    while low < high:
        middle = (low + high) // 2
        if values[middle] < target:
            low = middle + 1
        else:
            high = middle
    if low < len(values) and values[low] == target:
        return low
    return -1

print(binary_search([1, 3, 5, 7], 5))  # 2
