"""
Problem Statement: Find the greatest profit from one buy followed by one
sell, or zero when no profitable trade exists.
Class & Topic: Bonus Python | Arrays - Best Time to Buy and Sell Stock
Difficulty: Intermediate
Platform Style: LeetCode-style Solution class
Concepts Used: Greedy scan, minimum-so-far tracking
Complexity: O(n) time and O(1) extra space
"""


class Solution:
    def maxProfit(self, prices):
        lowest_price = float("inf")
        greatest_profit = 0

        for price in prices:
            lowest_price = min(lowest_price, price)
            greatest_profit = max(greatest_profit, price - lowest_price)

        return greatest_profit


if __name__ == "__main__":
    print(Solution().maxProfit([7, 1, 5, 3, 6, 4]))

"""
Sample Input:
prices = [7, 1, 5, 3, 6, 4]

Sample Output:
5
"""
