"""Question: How do you swap two variables in Python?

Solution: See the implementation below.
Explanation: Tuple assignment evaluates the right-hand side before assigning either name, so no temporary variable is needed.
Why useful: It tests core assignment behavior and leads to readable Python.
"""

def swap(left, right):
    return right, left

first, second = swap("tea", "coffee")
print(first, second)
