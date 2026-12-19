"""
Problem Statement: Starting with n zeros, apply inclusive 1-based range
increments and return the largest final value.
Class & Topic: Bonus Python | Arrays - Range Updates
Difficulty: Complex
Platform Style: HackerRank-style stdin/stdout
Concepts Used: Difference arrays, prefix sums, range processing
Complexity: O(n + q) time and O(n) space for q updates
"""

import sys


def maximum_after_updates(size, updates):
    if size < 0:
        raise ValueError("Array size must be non-negative.")
    difference = [0] * (size + 1)

    for start, end, amount in updates:
        if not 1 <= start <= end <= size:
            raise ValueError("Each update must use valid 1-based inclusive indexes.")
        difference[start - 1] += amount
        difference[end] -= amount

    running_total = 0
    maximum = 0
    for index in range(size):
        running_total += difference[index]
        maximum = max(maximum, running_total)
    return maximum


def main():
    tokens = list(map(int, sys.stdin.buffer.read().split()))
    if not tokens:
        return
    if len(tokens) < 2:
        raise ValueError("Input must start with array size and update count.")
    size, update_count = tokens[:2]
    if update_count < 0 or len(tokens) != 2 + update_count * 3:
        raise ValueError("Input must contain the declared number of update triples.")
    updates = [
        tuple(tokens[index:index + 3])
        for index in range(2, len(tokens), 3)
    ]
    print(maximum_after_updates(size, updates))


if __name__ == "__main__":
    main()

"""
Sample Input:
5 3
1 2 100
2 5 100
3 4 100

Sample Output:
200
"""
