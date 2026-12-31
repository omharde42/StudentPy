"""Question 128: How does return differ from print?

Level: Standard
Topic: Functions, Scope, and Reuse
Matching explanation: limitless/notes/functions/128_how_does_return_differ_from_print.md

Run this example and explain its output.
"""

def factorial(n):
    return 1 if n < 2 else n * factorial(n - 1)
print(factorial(5))
