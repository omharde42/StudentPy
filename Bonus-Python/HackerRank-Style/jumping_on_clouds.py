"""
Problem Statement: Find the fewest jumps to reach the last cloud when each
jump moves one or two positions and thunderheads must be avoided.
Class & Topic: Bonus Python | Greedy - Jumping on the Clouds
Difficulty: Intermediate
Platform Style: HackerRank-style stdin/stdout
Concepts Used: Greedy choice, index tracking
Complexity: O(n) time and O(1) extra space
"""

import sys


def jumping_on_clouds(clouds):
    if not clouds or clouds[0] != 0 or clouds[-1] != 0:
        raise ValueError("The first and last clouds must be safe.")
    if any(cloud not in (0, 1) for cloud in clouds):
        raise ValueError("Clouds must be represented by 0 or 1.")

    jumps = current = 0
    last = len(clouds) - 1
    while current < last:
        if current + 2 <= last and clouds[current + 2] == 0:
            current += 2
        elif clouds[current + 1] == 0:
            current += 1
        else:
            return -1
        jumps += 1
    return jumps


def main():
    tokens = list(map(int, sys.stdin.buffer.read().split()))
    if not tokens:
        return
    size = tokens[0]
    if size < 0 or len(tokens) != size + 1:
        raise ValueError("Input must contain the declared number of clouds.")
    print(jumping_on_clouds(tokens[1:]))


if __name__ == "__main__":
    main()

"""
Sample Input:
7
0 0 1 0 0 1 0

Sample Output:
4
"""
