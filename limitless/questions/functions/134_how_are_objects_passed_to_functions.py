"""Question 134: How are objects passed to functions?

Level: Important
Topic: Functions, Scope, and Reuse
Matching explanation: limitless/notes/functions/134_how_are_objects_passed_to_functions.md

Run this example and explain its output.
"""

def add(a, b=0):
    return a + b
print(add(4), add(4, 3))
