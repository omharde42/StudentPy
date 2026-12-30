"""
Problem Statement: Find the index of a target in an ascending list, or -1
when the target is absent.
Class & Topic: Bonus Python | Searching - Binary Search
Difficulty: Intermediate
Platform Style: LeetCode-style Solution class
Concepts Used: Binary search, interval narrowing
Complexity: O(log n) time and O(1) extra space
"""


class Solution:
    def search(self, nums, target):
        left, right = 0, len(nums) - 1

        while left <= right:
            middle = (left + right) // 2
            if nums[middle] == target:
                return middle
            if nums[middle] < target:
                left = middle + 1
            else:
                right = middle - 1

        return -1


if __name__ == "__main__":
    print(Solution().search([-1, 0, 3, 5, 9, 12], 9))

"""
Sample Input:
nums = [-1, 0, 3, 5, 9, 12], target = 9

Sample Output:
4
"""
