"""Question 096: How can nested lists be aliased accidentally?

Level: Advanced
Topic: Lists, Tuples, and Sequences
Matching explanation: limitless/notes/lists_tuples_sequences/096_how_can_nested_lists_be_aliased_accidentally.md

Run this example and explain its output.
"""

matrix = [[0] * 2 for _ in range(3)]
print(matrix)
