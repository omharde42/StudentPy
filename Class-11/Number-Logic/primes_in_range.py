"""
Problem Statement: Display every prime number between two integers, inclusive.
Class & Topic: Class 11 | Number Logic - Prime Numbers
Difficulty: Intermediate
Concepts Used: Functions, loops, divisibility, input validation
"""


def is_prime(number):
    """Return whether number is prime using trial division up to its square root."""
    if number < 2:
        return False

    divisor = 2
    while divisor * divisor <= number:
        if number % divisor == 0:
            return False
        divisor += 1
    return True


def main():
    # Sorting the endpoints makes the program work in either input order.
    start = int(input("Enter the first integer: "))
    end = int(input("Enter the second integer: "))
    lower, upper = sorted((start, end))

    primes = [number for number in range(lower, upper + 1) if is_prime(number)]
    print("Prime numbers:", primes if primes else "none")


if __name__ == "__main__":
    main()

"""
Sample Input:
Enter the first integer: 10
Enter the second integer: 2

Sample Output:
Prime numbers: [2, 3, 5, 7]
"""
