"""Question: Find the first index of a target in a sorted list that may contain duplicates.

Solution: See the implementation below.
Explanation: Use a lower-bound binary search and verify the candidate after the loop.
Why useful: It tests interval invariants and a common duplicate-related binary-search edge case.
"""

def first_index(values, target):
    low, high = 0, len(values)
    while low < high:
        middle = (low + high) // 2
        if values[middle] < target:
            low = middle + 1
        else:
            high = middle
    return low if low < len(values) and values[low] == target else -1

print(first_index([1, 2, 2, 2, 5], 2))
