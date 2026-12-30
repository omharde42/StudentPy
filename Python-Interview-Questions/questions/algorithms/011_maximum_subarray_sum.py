"""Question: Find the maximum sum of a non-empty contiguous subarray.

Solution: See the implementation below.
Explanation: Kadane’s algorithm tracks the best subarray ending at the current position and the best overall.
Why useful: It tests dynamic state updates and handling of all-negative arrays.
"""

def maximum_subarray(values):
    if not values:
        raise ValueError("values must not be empty")
    ending_here = best = values[0]
    for value in values[1:]:
        ending_here = max(value, ending_here + value)
        best = max(best, ending_here)
    return best

print(maximum_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))
