"""
Problem Statement: Return an array where each position contains the product
of all input values except the value at that position.
Class & Topic: Bonus Python | Arrays - Product of Array Except Self
Difficulty: Complex
Platform Style: LeetCode-style Solution class
Concepts Used: Prefix products, suffix products
Complexity: O(n) time and O(1) extra space, excluding the output
"""


class Solution:
    def productExceptSelf(self, nums):
        products = [1] * len(nums)
        prefix_product = 1

        for index, number in enumerate(nums):
            products[index] = prefix_product
            prefix_product *= number

        suffix_product = 1
        for index in range(len(nums) - 1, -1, -1):
            products[index] *= suffix_product
            suffix_product *= nums[index]

        return products


if __name__ == "__main__":
    print(Solution().productExceptSelf([1, 2, 3, 4]))

"""
Sample Input:
nums = [1, 2, 3, 4]

Sample Output:
[24, 12, 8, 6]
"""
