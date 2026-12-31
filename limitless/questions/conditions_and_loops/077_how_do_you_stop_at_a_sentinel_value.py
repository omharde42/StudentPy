"""Question 077: How do you stop at a sentinel value?

Level: Advanced
Topic: Conditions and Loops
Matching explanation: limitless/notes/conditions_and_loops/077_how_do_you_stop_at_a_sentinel_value.md

Run this example and explain its output.
"""

score = 82
grade = "A" if score >= 90 else "B" if score >= 80 else "C"
print(grade)
