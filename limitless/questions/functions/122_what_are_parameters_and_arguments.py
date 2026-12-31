"""Question 122: What are parameters and arguments?

Level: Standard
Topic: Functions, Scope, and Reuse
Matching explanation: limitless/notes/functions/122_what_are_parameters_and_arguments.md

Run this example and explain its output.
"""

def add(a, b=0):
    return a + b
print(add(4), add(4, 3))
