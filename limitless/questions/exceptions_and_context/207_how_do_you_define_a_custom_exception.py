"""Question 207: How do you define a custom exception?

Level: Standard
Topic: Exceptions and Context Managers
Matching explanation: limitless/notes/exceptions_and_context/207_how_do_you_define_a_custom_exception.md

Run this example and explain its output.
"""

try:
    int("x")
except ValueError as error:
    print(type(error).__name__)
