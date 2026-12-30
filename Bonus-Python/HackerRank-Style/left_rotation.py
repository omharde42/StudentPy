"""
Problem Statement: Rotate a list left by a given number of positions.
Class & Topic: Bonus Python | Arrays - Left Rotation
Difficulty: Beginner
Platform Style: HackerRank-style stdin/stdout
Concepts Used: Lists, slicing, modulo
Complexity: O(n) time and O(n) output space
"""

import sys


def rotate_left(values, rotations):
    if not values:
        return []
    offset = rotations % len(values)
    return values[offset:] + values[:offset]


def main():
    tokens = list(map(int, sys.stdin.buffer.read().split()))
    if not tokens:
        return
    if len(tokens) < 2:
        raise ValueError("Input must contain a size and rotation count.")
    size, rotations = tokens[:2]
    if size < 0 or len(tokens) != size + 2:
        raise ValueError("Input must contain the declared number of values.")
    print(*rotate_left(tokens[2:], rotations))


if __name__ == "__main__":
    main()

"""
Sample Input:
5 4
1 2 3 4 5

Sample Output:
5 1 2 3 4
"""
