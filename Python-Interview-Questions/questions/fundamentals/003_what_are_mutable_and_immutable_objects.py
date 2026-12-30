"""Question: What are mutable and immutable objects?

Solution: A mutable object can change in place (for example, `list` or
`dict`); an immutable object cannot (for example, `int`, `str`, or `tuple`).
Rebinding a variable is different from changing the object it refers to.

Explanation: If two variables refer to the same mutable object, changing
it through one variable is visible through the other. Immutable values avoid
that kind of shared in-place change.

Why useful: This distinction is essential for understanding function
arguments, shared state, dictionary keys, and default arguments.
"""
