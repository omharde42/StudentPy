"""
Problem Statement: Check whether an integer is an Armstrong number.
Class & Topic: Class 11 | Number Logic - Armstrong Numbers
Difficulty: Intermediate
Concepts Used: Strings, loops, powers, numeric validation
"""


def is_armstrong(number):
    """Compare a number with the sum of its digits raised to digit-count power."""
    digits = str(abs(number))
    power = len(digits)
    digit_sum = sum(int(digit) ** power for digit in digits)
    return number >= 0 and digit_sum == number


def main():
    number = int(input("Enter a non-negative integer: "))
    if number < 0:
        print("Please enter a non-negative integer.")
    elif is_armstrong(number):
        print(number, "is an Armstrong number.")
    else:
        print(number, "is not an Armstrong number.")


if __name__ == "__main__":
    main()

"""
Sample Input:
Enter a non-negative integer: 153

Sample Output:
153 is an Armstrong number.
"""
