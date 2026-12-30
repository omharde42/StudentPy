"""Question: Merge two already-sorted lists

Solution:

```python
def merge_sorted(left, right):
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged

print(merge_sorted([1, 4, 8], [2, 3, 9]))  # [1, 2, 3, 4, 8, 9]
```

Explanation: Two pointers select the next smallest value. Time is
`O(n + m)` and output space is `O(n + m)`.

Why useful: This is the core merge step in merge sort and a useful
multi-source data-processing pattern.
"""
def merge_sorted(left, right):
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged

print(merge_sorted([1, 4, 8], [2, 3, 9]))  # [1, 2, 3, 4, 8, 9]
