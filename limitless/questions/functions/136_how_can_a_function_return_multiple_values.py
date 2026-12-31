"""Question 136: How can a function return multiple values?

Level: Advanced
Topic: Functions, Scope, and Reuse
Matching explanation: limitless/notes/functions/136_how_can_a_function_return_multiple_values.md

Run this example and explain its output.
"""

def factorial(n):
    return 1 if n < 2 else n * factorial(n - 1)
print(factorial(5))
