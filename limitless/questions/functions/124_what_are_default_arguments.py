"""Question 124: What are default arguments?

Level: Standard
Topic: Functions, Scope, and Reuse
Matching explanation: limitless/notes/functions/124_what_are_default_arguments.md

Run this example and explain its output.
"""

def factorial(n):
    return 1 if n < 2 else n * factorial(n - 1)
print(factorial(5))
