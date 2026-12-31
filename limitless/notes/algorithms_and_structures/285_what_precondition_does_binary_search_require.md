# Question 285: What precondition does binary search require?

**Level:** Standard
**Topic:** Algorithms and Data Structures

## Explanation

Choose structures by operation costs and required semantics. Dictionaries and sets offer average constant-time membership; sorting often costs O(n log n); binary search requires sorted input.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/algorithms_and_structures/285_what_precondition_does_binary_search_require.py) contains this runnable example:

```python
def binary_search(a, x):
    lo, hi = 0, len(a) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if a[mid] == x: return mid
        if a[mid] < x: lo = mid + 1
        else: hi = mid - 1
    return -1
print(binary_search([1, 3, 5, 7], 5))
```

**Output:**

```text
2
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
