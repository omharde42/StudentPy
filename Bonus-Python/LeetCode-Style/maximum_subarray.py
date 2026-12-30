"""
Problem Statement: Find the largest sum of any contiguous, non-empty
subarray.
Class & Topic: Bonus Python | Arrays - Maximum Subarray
Difficulty: Intermediate
Platform Style: LeetCode-style Solution class
Concepts Used: Kadane's algorithm, running sums
Complexity: O(n) time and O(1) extra space
"""


class Solution:
    def maxSubArray(self, nums):
        if not nums:
            raise ValueError("At least one number is required.")

        best_ending_here = best_overall = nums[0]
        for number in nums[1:]:
            best_ending_here = max(number, best_ending_here + number)
            best_overall = max(best_overall, best_ending_here)
        return best_overall


if __name__ == "__main__":
    print(Solution().maxSubArray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))

"""
Sample Input:
nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

Sample Output:
6
"""
