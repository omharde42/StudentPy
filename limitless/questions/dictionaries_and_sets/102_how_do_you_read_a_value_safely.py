"""Question 102: How do you read a value safely?

Level: Standard
Topic: Dictionaries and Sets
Matching explanation: limitless/notes/dictionaries_and_sets/102_how_do_you_read_a_value_safely.md

Run this example and explain its output.
"""

scores = {"Ada": 90}
scores["Lin"] = 95
print(list(scores.items()))
