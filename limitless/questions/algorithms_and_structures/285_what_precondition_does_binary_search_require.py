"""Question 285: What precondition does binary search require?

Level: Standard
Topic: Algorithms and Data Structures
Matching explanation: limitless/notes/algorithms_and_structures/285_what_precondition_does_binary_search_require.md

Run this example and explain its output.
"""

def binary_search(a, x):
    lo, hi = 0, len(a) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if a[mid] == x: return mid
        if a[mid] < x: lo = mid + 1
        else: hi = mid - 1
    return -1
print(binary_search([1, 3, 5, 7], 5))
