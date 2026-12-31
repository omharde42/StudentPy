"""Question 217: What is exception propagation?

Level: Advanced
Topic: Exceptions and Context Managers
Matching explanation: limitless/notes/exceptions_and_context/217_what_is_exception_propagation.md

Run this example and explain its output.
"""

try:
    n = int("12")
except ValueError:
    n = 0
print(n)
