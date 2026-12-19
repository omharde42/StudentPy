"""
Problem Statement: Check whether a non-negative integer reads the same from
left to right and from right to left.
Class & Topic: Class 11 | Number Logic - Palindrome Numbers
Difficulty: Beginner
Concepts Used: Integer conversion, strings, slicing, conditionals
"""


def is_palindrome(number):
    """Compare the digit text with its reverse; negative signs are not digits."""
    digits = str(number)
    return number >= 0 and digits == digits[::-1]


def main():
    try:
        number = int(input("Enter a non-negative integer: "))
    except ValueError:
        print("Please enter a whole number.")
        return

    if number < 0:
        print("Please enter a non-negative integer.")
    elif is_palindrome(number):
        print(number, "is a palindrome.")
    else:
        print(number, "is not a palindrome.")


if __name__ == "__main__":
    main()

"""
Sample Input:
Enter a non-negative integer: 1221

Sample Output:
1221 is a palindrome.
"""
