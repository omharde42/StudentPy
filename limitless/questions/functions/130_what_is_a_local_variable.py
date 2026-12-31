"""Question 130: What is a local variable?

Level: Important
Topic: Functions, Scope, and Reuse
Matching explanation: limitless/notes/functions/130_what_is_a_local_variable.md

Run this example and explain its output.
"""

def add(a, b=0):
    return a + b
print(add(4), add(4, 3))
