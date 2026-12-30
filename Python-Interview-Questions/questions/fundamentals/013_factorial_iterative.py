"""Question: Calculate the factorial of a non-negative integer.

Solution: See the implementation below.
Explanation: Multiply the integers from 2 through n; by definition, 0! and 1! are 1.
Why useful: It tests loops, input validation, and boundary cases.
"""

def factorial(number):
    if number < 0:
        raise ValueError("number must be non-negative")
    result = 1
    for value in range(2, number + 1):
        result *= value
    return result

print(factorial(5))
