"""Question 206: How does raise from preserve a cause?

Level: Standard
Topic: Exceptions and Context Managers
Matching explanation: limitless/notes/exceptions_and_context/206_how_does_raise_from_preserve_a_cause.md

Run this example and explain its output.
"""

try:
    result = 10 / 2
except ZeroDivisionError:
    result = None
else:
    result = round(result, 1)
print(result)
