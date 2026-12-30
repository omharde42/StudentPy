"""Question: Find the greatest common divisor of two integers.

Solution: See the implementation below.
Explanation: Euclid’s algorithm repeatedly replaces the pair (a, b) with (b, a % b) until b is zero.
Why useful: It checks mathematical reasoning and recognition of an efficient classic algorithm.
"""

def gcd(left, right):
    left, right = abs(left), abs(right)
    while right:
        left, right = right, left % right
    return left

print(gcd(54, 24))
