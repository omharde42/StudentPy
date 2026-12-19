"""
Problem Statement: Return the two distinct indexes whose values add to target.
Class & Topic: Bonus Python | Hash Maps - Two Sum
Difficulty: Intermediate
Platform Style: LeetCode-style Solution class
Concepts Used: Lists, dictionaries, one-pass lookup
Complexity: O(n) time and O(n) extra space
"""


class Solution:
    def twoSum(self, nums, target):
        seen = {}
        for index, value in enumerate(nums):
            complement = target - value
            if complement in seen:
                return [seen[complement], index]
            seen[value] = index
        return []


if __name__ == "__main__":
    numbers = [2, 7, 11, 15]
    target = 9
    print(Solution().twoSum(numbers, target))

"""
Sample Input:
nums = [2, 7, 11, 15], target = 9

Sample Output:
[0, 1]
"""
