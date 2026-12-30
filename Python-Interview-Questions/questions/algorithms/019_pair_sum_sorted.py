"""Question: Find two values in a sorted list that add to a target.

Solution: See the implementation below.
Explanation: Move a left and right pointer inward based on whether their sum is too small or too large.
Why useful: It shows how sorted input enables a linear-time two-pointer approach.
"""

def pair_sum_sorted(values, target):
    left, right = 0, len(values) - 1
    while left < right:
        total = values[left] + values[right]
        if total == target:
            return values[left], values[right]
        if total < target:
            left += 1
        else:
            right -= 1
    return None

print(pair_sum_sorted([1, 3, 4, 6, 8], 10))
