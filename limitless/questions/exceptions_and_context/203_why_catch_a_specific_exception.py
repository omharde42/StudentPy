"""Question 203: Why catch a specific exception?

Level: Standard
Topic: Exceptions and Context Managers
Matching explanation: limitless/notes/exceptions_and_context/203_why_catch_a_specific_exception.md

Run this example and explain its output.
"""

try:
    int("x")
except ValueError as error:
    print(type(error).__name__)
