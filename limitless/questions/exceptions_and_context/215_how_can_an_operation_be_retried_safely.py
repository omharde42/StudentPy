"""Question 215: How can an operation be retried safely?

Level: Important
Topic: Exceptions and Context Managers
Matching explanation: limitless/notes/exceptions_and_context/215_how_can_an_operation_be_retried_safely.md

Run this example and explain its output.
"""

try:
    int("x")
except ValueError as error:
    print(type(error).__name__)
