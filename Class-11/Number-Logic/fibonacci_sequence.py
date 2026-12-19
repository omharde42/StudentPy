"""
Problem Statement: Print the first n terms of the Fibonacci sequence.
Class & Topic: Class 11 | Number Logic - Sequences
Difficulty: Beginner
Concepts Used: Variables, loops, sequence generation, input validation
"""


def fibonacci_terms(count):
    """Build the requested sequence iteratively without recursive calls."""
    terms = []
    first, second = 0, 1

    for _ in range(count):
        terms.append(first)
        first, second = second, first + second

    return terms


def main():
    count = int(input("How many terms do you want? "))
    if count < 0:
        print("Please enter a non-negative number of terms.")
        return

    print("Fibonacci sequence:", fibonacci_terms(count))


if __name__ == "__main__":
    main()

"""
Sample Input:
How many terms do you want? 7

Sample Output:
Fibonacci sequence: [0, 1, 1, 2, 3, 5, 8]
"""
