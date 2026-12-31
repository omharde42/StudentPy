"""Question 297: How can memoization improve recursion?

Level: Advanced
Topic: Algorithms and Data Structures
Matching explanation: limitless/notes/algorithms_and_structures/297_how_can_memoization_improve_recursion.md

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
