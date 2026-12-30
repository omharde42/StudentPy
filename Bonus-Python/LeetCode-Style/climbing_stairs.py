"""
Problem Statement: Count the distinct ways to reach the top when each move
climbs either one or two steps.
Class & Topic: Bonus Python | Dynamic Programming - Climbing Stairs
Difficulty: Intermediate
Platform Style: LeetCode-style Solution class
Concepts Used: Dynamic programming, Fibonacci sequence
Complexity: O(n) time and O(1) extra space
"""


class Solution:
    def climbStairs(self, steps):
        if steps < 0:
            raise ValueError("The number of steps must be non-negative.")

        one_step_before = two_steps_before = 1
        for _ in range(steps):
            one_step_before, two_steps_before = (
                one_step_before + two_steps_before,
                one_step_before,
            )
        return two_steps_before


if __name__ == "__main__":
    print(Solution().climbStairs(5))

"""
Sample Input:
steps = 5

Sample Output:
8
"""
