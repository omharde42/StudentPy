"""
Problem Statement: Find the greatest sum of any hourglass in a 6-by-6 grid.
Class & Topic: Bonus Python | Arrays - 2D Array DS
Difficulty: Intermediate
Platform Style: HackerRank-style stdin/stdout
Concepts Used: Matrix traversal, fixed-shape neighborhoods
Complexity: O(1) time and space for the fixed 6-by-6 input
"""

import sys


def maximum_hourglass_sum(grid):
    if len(grid) != 6 or any(len(row) != 6 for row in grid):
        raise ValueError("The grid must be exactly 6 by 6.")

    return max(
        sum(grid[row][column:column + 3])
        + grid[row + 1][column + 1]
        + sum(grid[row + 2][column:column + 3])
        for row in range(4)
        for column in range(4)
    )


def main():
    values = list(map(int, sys.stdin.buffer.read().split()))
    if not values:
        return
    if len(values) != 36:
        raise ValueError("Input must contain exactly 36 grid values.")
    grid = [values[index:index + 6] for index in range(0, 36, 6)]
    print(maximum_hourglass_sum(grid))


if __name__ == "__main__":
    main()

"""
Sample Input:
1 1 1 0 0 0
0 1 0 0 0 0
1 1 1 0 0 0
0 0 2 4 4 0
0 0 0 2 0 0
0 0 1 2 4 0

Sample Output:
19
"""
