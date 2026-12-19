"""
Problem Statement: Find the greatest common divisor and least common multiple
of two integers.
Class & Topic: Class 11 | Number Logic - GCD and LCM
Difficulty: Intermediate
Concepts Used: Functions, Euclidean algorithm, absolute values
"""


def gcd(first, second):
    """Use Euclid's algorithm; it also works when either input is negative."""
    first, second = abs(first), abs(second)
    while second:
        first, second = second, first % second
    return first


def lcm(first, second):
    """Use the GCD identity and define the LCM of a pair containing zero as zero."""
    if first == 0 or second == 0:
        return 0
    return abs(first // gcd(first, second) * second)


def main():
    first = int(input("Enter the first integer: "))
    second = int(input("Enter the second integer: "))
    print("GCD:", gcd(first, second))
    print("LCM:", lcm(first, second))


if __name__ == "__main__":
    main()

"""
Sample Input:
Enter the first integer: 18
Enter the second integer: 24

Sample Output:
GCD: 6
LCM: 72
"""
