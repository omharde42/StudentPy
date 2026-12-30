"""Question: Write a function that identifies an even or odd integer.

Solution: See the implementation below.
Explanation: An integer is even when its remainder after division by two is zero.
Why useful: It checks conditionals, parameters, return values, and the modulo operator.
"""

def parity(number):
    return "even" if number % 2 == 0 else "odd"

print(parity(14))
