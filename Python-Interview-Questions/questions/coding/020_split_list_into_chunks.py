"""Question: Split a list into consecutive chunks of a requested positive size.

Solution: See the implementation below.
Explanation: Advance by chunk size and use slicing for each piece; reject non-positive sizes.
Why useful: It tests range stepping and input validation for reusable helpers.
"""

def chunks(values, size):
    if size <= 0:
        raise ValueError("size must be positive")
    return [values[index:index + size] for index in range(0, len(values), size)]

print(chunks([1, 2, 3, 4, 5], 2))
