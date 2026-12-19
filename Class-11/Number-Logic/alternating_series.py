"""
Problem Statement: Find the sum of the first n terms of the series
1 - 2 + 3 - 4 + 5 - ... .
Class & Topic: Class 11 | Number Logic - Series
Difficulty: Beginner
Concepts Used: Loops, conditionals, running totals, input validation
"""


def alternating_sum(count):
    """Add odd-position terms and subtract even-position terms."""
    total = 0
    for term in range(1, count + 1):
        total += term if term % 2 else -term
    return total


def main():
    count = int(input("Enter the number of terms: "))
    if count < 0:
        print("Please enter a non-negative number of terms.")
        return
    print("Series sum:", alternating_sum(count))


if __name__ == "__main__":
    main()

"""
Sample Input:
Enter the number of terms: 5

Sample Output:
Series sum: 3
"""
