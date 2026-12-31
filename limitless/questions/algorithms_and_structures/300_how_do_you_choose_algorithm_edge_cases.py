"""Question 300: How do you choose algorithm edge cases?

Level: Advanced
Topic: Algorithms and Data Structures
Matching explanation: limitless/notes/algorithms_and_structures/300_how_do_you_choose_algorithm_edge_cases.md

Run this example and explain its output.
"""

def has_duplicate(values): return len(values) != len(set(values))
print(has_duplicate([1, 2, 1]))
