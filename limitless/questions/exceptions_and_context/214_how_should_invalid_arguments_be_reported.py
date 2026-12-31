"""Question 214: How should invalid arguments be reported?

Level: Important
Topic: Exceptions and Context Managers
Matching explanation: limitless/notes/exceptions_and_context/214_how_should_invalid_arguments_be_reported.md

Run this example and explain its output.
"""

try:
    result = 10 / 2
except ZeroDivisionError:
    result = None
else:
    result = round(result, 1)
print(result)
