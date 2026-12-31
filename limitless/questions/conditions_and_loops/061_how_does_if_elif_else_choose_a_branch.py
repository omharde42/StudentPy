"""Question 061: How does if/elif/else choose a branch?

Level: Standard
Topic: Conditions and Loops
Matching explanation: limitless/notes/conditions_and_loops/061_how_does_if_elif_else_choose_a_branch.md

Run this example and explain its output.
"""

score = 82
grade = "A" if score >= 90 else "B" if score >= 80 else "C"
print(grade)
