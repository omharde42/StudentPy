"""Question: When is a dictionary better than a list?

Solution: Use a dictionary when data is naturally keyed and you need
average `O(1)` lookup by key. A list is often better for ordered sequences,
index-based access, or simple iteration.

Explanation: A dictionary uses hashing and requires hashable keys. Its
lookup is average constant time, though worst-case behavior can differ.

Why useful: The data structure choice often determines whether an
algorithm is practical for large input.
"""
