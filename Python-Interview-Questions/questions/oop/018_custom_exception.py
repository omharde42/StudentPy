"""Question: Define and raise an exception for an invalid product quantity.

Solution: See the implementation below.
Explanation: Subclass `ValueError` so callers can catch the domain error or its standard parent type.
Why useful: It tests meaningful error design and makes invalid states easier to diagnose.
"""

class InvalidQuantityError(ValueError):
    pass

def validate_quantity(quantity):
    if quantity <= 0:
        raise InvalidQuantityError("quantity must be positive")
    return quantity

print(validate_quantity(3))
