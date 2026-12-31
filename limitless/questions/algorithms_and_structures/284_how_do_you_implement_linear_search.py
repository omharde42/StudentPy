"""Question 284: How do you implement linear search?

Level: Standard
Topic: Algorithms and Data Structures
Matching explanation: limitless/notes/algorithms_and_structures/284_how_do_you_implement_linear_search.md

Run this example and explain its output.
"""

def has_duplicate(values): return len(values) != len(set(values))
print(has_duplicate([1, 2, 1]))
