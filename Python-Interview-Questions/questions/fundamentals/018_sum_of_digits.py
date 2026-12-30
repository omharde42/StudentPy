"""Question: Find the sum of the decimal digits of an integer.

Solution: See the implementation below.
Explanation: Convert the absolute value to text and sum each digit, or use repeated modulo and division.
Why useful: It tests conversion and iteration, including handling negative input.
"""

def digit_sum(number):
    return sum(int(digit) for digit in str(abs(number)))

print(digit_sum(-507))
