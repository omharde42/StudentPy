"""Question 219: What does contextlib.suppress do?

Level: Advanced
Topic: Exceptions and Context Managers
Matching explanation: limitless/notes/exceptions_and_context/219_what_does_contextlib_suppress_do.md

Run this example and explain its output.
"""

try:
    int("x")
except ValueError as error:
    print(type(error).__name__)
