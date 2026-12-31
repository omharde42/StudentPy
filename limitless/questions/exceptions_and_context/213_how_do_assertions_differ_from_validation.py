"""Question 213: How do assertions differ from validation?

Level: Important
Topic: Exceptions and Context Managers
Matching explanation: limitless/notes/exceptions_and_context/213_how_do_assertions_differ_from_validation.md

Run this example and explain its output.
"""

try:
    n = int("12")
except ValueError:
    n = 0
print(n)
