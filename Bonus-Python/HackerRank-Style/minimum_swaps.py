"""
Problem Statement: Find the minimum number of swaps needed to arrange a list
of distinct integers in ascending order.
Class & Topic: Bonus Python | Arrays - Minimum Swaps
Difficulty: Complex
Platform Style: HackerRank-style stdin/stdout
Concepts Used: Sorting, dictionaries, index tracking, greedy swaps
Complexity: O(n log n) time for sorting and O(n) extra space
"""

import sys


def minimum_swaps_to_sort(values):
    if len(set(values)) != len(values):
        raise ValueError("This challenge requires distinct values.")

    target = sorted(values)
    position = {value: index for index, value in enumerate(values)}
    swaps = 0

    for index, correct_value in enumerate(target):
        if values[index] == correct_value:
            continue

        swap_index = position[correct_value]
        displaced_value = values[index]
        values[index], values[swap_index] = values[swap_index], values[index]
        position[displaced_value] = swap_index
        position[correct_value] = index
        swaps += 1

    return swaps


def main():
    tokens = list(map(int, sys.stdin.buffer.read().split()))
    if not tokens:
        return
    size = tokens[0]
    if size < 0 or len(tokens) != size + 1:
        raise ValueError("Input must contain the declared number of integers.")
    print(minimum_swaps_to_sort(tokens[1:]))


if __name__ == "__main__":
    main()

"""
Sample Input:
4
4 3 1 2

Sample Output:
3
"""
