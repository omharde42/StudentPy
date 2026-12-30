"""Question: Rotate a list right by k positions without changing its order otherwise.

Solution: See the implementation below.
Explanation: Reduce k modulo the list length, then concatenate the suffix and prefix.
Why useful: It tests indexing, modulo behavior, and empty-list handling.
"""

def rotate_right(values, steps):
    if not values:
        return []
    steps %= len(values)
    return values[-steps:] + values[:-steps] if steps else values[:]

print(rotate_right([1, 2, 3, 4, 5], 2))
