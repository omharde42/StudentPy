"""Question 218: How do you clean up after failure?

Level: Advanced
Topic: Exceptions and Context Managers
Matching explanation: limitless/notes/exceptions_and_context/218_how_do_you_clean_up_after_failure.md

Run this example and explain its output.
"""

try:
    result = 10 / 2
except ZeroDivisionError:
    result = None
else:
    result = round(result, 1)
print(result)
