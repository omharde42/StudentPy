"""Question 209: How does with manage resources?

Level: Important
Topic: Exceptions and Context Managers
Matching explanation: limitless/notes/exceptions_and_context/209_how_does_with_manage_resources.md

Run this example and explain its output.
"""

try:
    n = int("12")
except ValueError:
    n = 0
print(n)
