"""Question 211: What is exception chaining?

Level: Important
Topic: Exceptions and Context Managers
Matching explanation: limitless/notes/exceptions_and_context/211_what_is_exception_chaining.md

Run this example and explain its output.
"""

try:
    int("x")
except ValueError as error:
    print(type(error).__name__)
