"""
Problem Statement: Combine overlapping numeric intervals and return the
resulting non-overlapping intervals in increasing order.
Class & Topic: Bonus Python | Sorting - Interval Merging
Difficulty: Complex
Platform Style: LeetCode-style Solution class
Concepts Used: Sorting, iteration, boundary comparisons
Complexity: O(n log n) time for sorting and O(n) output space
"""


class Solution:
    def merge(self, intervals):
        if not intervals:
            return []

        if any(
            len(interval) != 2 or interval[0] > interval[1]
            for interval in intervals
        ):
            raise ValueError("Each interval must be [start, end] with start <= end.")
        ordered = sorted(intervals, key=lambda interval: interval[0])
        merged = []
        for interval in ordered:
            if not merged or interval[0] > merged[-1][1]:
                merged.append([interval[0], interval[1]])
            else:
                # Extend the current range only when the next one overlaps it.
                merged[-1][1] = max(merged[-1][1], interval[1])
        return merged


if __name__ == "__main__":
    ranges = [[1, 3], [2, 6], [8, 10], [9, 12]]
    print(Solution().merge(ranges))

"""
Sample Input:
intervals = [[1, 3], [2, 6], [8, 10], [9, 12]]

Sample Output:
[[1, 6], [8, 12]]
"""
