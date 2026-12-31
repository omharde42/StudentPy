"""Question 202: How do try and except work?

Level: Standard
Topic: Exceptions and Context Managers
Matching explanation: limitless/notes/exceptions_and_context/202_how_do_try_and_except_work.md

Run this example and explain its output.
"""

try:
    result = 10 / 2
except ZeroDivisionError:
    result = None
else:
    result = round(result, 1)
print(result)
