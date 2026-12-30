"""
Problem Statement: Count how many pairs of socks share the same color.
Class & Topic: Bonus Python | Dictionaries - Sock Merchant
Difficulty: Beginner
Platform Style: HackerRank-style stdin/stdout
Concepts Used: Sets, counting, integer division
Complexity: O(n) time and O(c) space for c distinct colors
"""

import sys


def sock_merchant(colors):
    color_counts = {}
    for color in colors:
        color_counts[color] = color_counts.get(color, 0) + 1
    return sum(count // 2 for count in color_counts.values())


def main():
    tokens = list(map(int, sys.stdin.buffer.read().split()))
    if not tokens:
        return
    count = tokens[0]
    if count < 0 or len(tokens) != count + 1:
        raise ValueError("Input must contain the declared number of sock colors.")
    print(sock_merchant(tokens[1:]))


if __name__ == "__main__":
    main()

"""
Sample Input:
9
10 20 20 10 10 30 50 10 20

Sample Output:
3
"""
