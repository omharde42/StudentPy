"""
Problem Statement: Count valleys crossed on a hike, where a valley begins
with a step below sea level and ends on returning to sea level.
Class & Topic: Bonus Python | Strings - Counting Valleys
Difficulty: Beginner
Platform Style: HackerRank-style stdin/stdout
Concepts Used: String iteration, running balance
Complexity: O(n) time and O(1) extra space
"""

import sys


def counting_valleys(path):
    altitude = valleys = 0
    for step in path:
        if step not in "UD":
            raise ValueError("The path may contain only U and D steps.")
        if step == "U":
            altitude += 1
            if altitude == 0:
                valleys += 1
        else:
            altitude -= 1
    return valleys


def main():
    tokens = sys.stdin.buffer.read().split()
    if not tokens:
        return
    if len(tokens) != 2:
        raise ValueError("Input must contain a step count and a path.")
    steps = int(tokens[0])
    path = tokens[1].decode()
    if steps < 0 or len(path) != steps:
        raise ValueError("Input must contain a step count and matching path.")
    print(counting_valleys(path))


if __name__ == "__main__":
    main()

"""
Sample Input:
8
UDDDUDUU

Sample Output:
1
"""
