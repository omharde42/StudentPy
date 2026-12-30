"""Question: Determine whether an integer greater than one is prime.

Solution: See the implementation below.
Explanation: Only test possible divisors up to the square root; any larger factor would pair with a smaller one.
Why useful: It demonstrates optimization from checking every number to checking only necessary candidates.
"""

from math import isqrt

def is_prime(number):
    if number < 2:
        return False
    return all(number % divisor for divisor in range(2, isqrt(number) + 1))

print(is_prime(29))
