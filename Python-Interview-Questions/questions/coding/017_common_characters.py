"""Question: Return the distinct characters shared by two strings.

Solution: See the implementation below.
Explanation: Intersect sets of characters; sort the result when deterministic output order is required.
Why useful: It tests set operations and clarifying whether duplicates and ordering matter.
"""

def common_characters(left, right):
    return sorted(set(left) & set(right))

print(common_characters("python", "phone"))
