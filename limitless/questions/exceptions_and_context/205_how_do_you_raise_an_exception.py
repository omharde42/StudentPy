"""Question 205: How do you raise an exception?

Level: Standard
Topic: Exceptions and Context Managers
Matching explanation: limitless/notes/exceptions_and_context/205_how_do_you_raise_an_exception.md

Run this example and explain its output.
"""

try:
    n = int("12")
except ValueError:
    n = 0
print(n)
