"""Question 140: How do you keep a function pure and testable?

Level: Advanced
Topic: Functions, Scope, and Reuse
Matching explanation: limitless/notes/functions/140_how_do_you_keep_a_function_pure_and_testable.md

Run this example and explain its output.
"""

def factorial(n):
    return 1 if n < 2 else n * factorial(n - 1)
print(factorial(5))
