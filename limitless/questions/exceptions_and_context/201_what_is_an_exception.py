"""Question 201: What is an exception?

Level: Standard
Topic: Exceptions and Context Managers
Matching explanation: limitless/notes/exceptions_and_context/201_what_is_an_exception.md

Run this example and explain its output.
"""

try:
    n = int("12")
except ValueError:
    n = 0
print(n)
