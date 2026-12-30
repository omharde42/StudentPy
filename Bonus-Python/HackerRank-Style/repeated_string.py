"""
Problem Statement: Count occurrences of the letter a in the first n
characters of an infinitely repeated string.
Class & Topic: Bonus Python | Strings - Repeated String
Difficulty: Beginner
Platform Style: HackerRank-style stdin/stdout
Concepts Used: Counting, quotient and remainder
Complexity: O(len(text)) time and O(1) extra space
"""

import sys


def repeated_string_count(text, length):
    if length < 0:
        raise ValueError("The requested length must be non-negative.")
    if not text and length:
        raise ValueError("A non-empty repeated string is required.")

    full_repeats, remainder = divmod(length, len(text)) if text else (0, 0)
    return (
        full_repeats * text.count("a")
        + text[:remainder].count("a")
    )


def main():
    lines = sys.stdin.buffer.read().split()
    if not lines:
        return
    if len(lines) != 2:
        raise ValueError("Input must contain a string and a length.")
    text = lines[0].decode()
    length = int(lines[1])
    print(repeated_string_count(text, length))


if __name__ == "__main__":
    main()

"""
Sample Input:
aba
10

Sample Output:
7
"""
