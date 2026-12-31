"""Question 132: What is a closure?

Level: Important
Topic: Functions, Scope, and Reuse
Matching explanation: limitless/notes/functions/132_what_is_a_closure.md

Run this example and explain its output.
"""

def factorial(n):
    return 1 if n < 2 else n * factorial(n - 1)
print(factorial(5))
