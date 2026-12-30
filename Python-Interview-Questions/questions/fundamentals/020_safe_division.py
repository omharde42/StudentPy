"""Question: Write a division function that reports a zero denominator clearly.

Solution: See the implementation below.
Explanation: Validate the denominator explicitly and raise a specific exception instead of silently returning a fake value.
Why useful: It tests defensive programming and meaningful error behavior.
"""

def divide(numerator, denominator):
    if denominator == 0:
        raise ZeroDivisionError("denominator cannot be zero")
    return numerator / denominator

print(divide(10, 4))
