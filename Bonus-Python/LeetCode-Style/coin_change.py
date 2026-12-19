"""
Problem Statement: Find the fewest supplied coin values needed to make an
amount, or return -1 when the amount cannot be made.
Class & Topic: Bonus Python | Dynamic Programming - Coin Change
Difficulty: Complex
Platform Style: LeetCode-style Solution class
Concepts Used: Dynamic programming, bottom-up table, unbounded choices
Complexity: O(amount * number_of_coins) time and O(amount) extra space
"""


class Solution:
    def coinChange(self, coins, amount):
        if amount < 0 or any(coin <= 0 for coin in coins):
            raise ValueError("Amount must be non-negative and coins must be positive.")

        unreachable = amount + 1
        fewest = [unreachable] * (amount + 1)
        fewest[0] = 0

        for current_amount in range(1, amount + 1):
            for coin in coins:
                if coin <= current_amount:
                    fewest[current_amount] = min(
                        fewest[current_amount],
                        fewest[current_amount - coin] + 1,
                    )

        return -1 if fewest[amount] == unreachable else fewest[amount]


if __name__ == "__main__":
    print(Solution().coinChange([1, 2, 5], 11))

"""
Sample Input:
coins = [1, 2, 5], amount = 11

Sample Output:
3
"""
