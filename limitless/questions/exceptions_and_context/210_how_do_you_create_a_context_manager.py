"""Question 210: How do you create a context manager?

Level: Important
Topic: Exceptions and Context Managers
Matching explanation: limitless/notes/exceptions_and_context/210_how_do_you_create_a_context_manager.md

Run this example and explain its output.
"""

try:
    result = 10 / 2
except ZeroDivisionError:
    result = None
else:
    result = round(result, 1)
print(result)
