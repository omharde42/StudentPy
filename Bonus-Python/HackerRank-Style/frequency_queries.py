"""
Problem Statement: Process add, remove-one, and frequency-check commands; for
each check, report whether any stored value occurs the requested number of times.
Class & Topic: Bonus Python | Hash Maps - Frequency Queries
Difficulty: Complex
Platform Style: HackerRank-style stdin/stdout
Concepts Used: Dictionaries, frequency counting, constant-time updates
Complexity: Expected O(1) time per command and O(n) space
"""

import sys


def process_queries(queries):
    value_counts = {}
    frequency_counts = {}
    answers = []

    for operation, value in queries:
        old_count = value_counts.get(value, 0)
        if operation == 1:
            new_count = old_count + 1
            value_counts[value] = new_count
            if old_count:
                frequency_counts[old_count] -= 1
            frequency_counts[new_count] = frequency_counts.get(new_count, 0) + 1
        elif operation == 2:
            if old_count:
                frequency_counts[old_count] -= 1
                if old_count == 1:
                    del value_counts[value]
                else:
                    value_counts[value] = old_count - 1
                    frequency_counts[old_count - 1] = (
                        frequency_counts.get(old_count - 1, 0) + 1
                    )
        elif operation == 3:
            answers.append(int(frequency_counts.get(value, 0) > 0))
        else:
            raise ValueError("Command type must be 1, 2, or 3.")

    return answers


def main():
    tokens = list(map(int, sys.stdin.buffer.read().split()))
    if not tokens:
        return
    query_count = tokens[0]
    if query_count < 0 or len(tokens) != 1 + query_count * 2:
        raise ValueError("Input must contain a count followed by that many command pairs.")
    commands = [
        (tokens[index], tokens[index + 1])
        for index in range(1, len(tokens), 2)
    ]
    answers = process_queries(commands)
    sys.stdout.write("\n".join(map(str, answers)))
    if answers:
        sys.stdout.write("\n")


if __name__ == "__main__":
    main()

"""
Sample Input:
8
1 5
1 5
3 2
1 7
3 1
2 5
3 2
3 1

Sample Output:
1
1
0
1
"""
