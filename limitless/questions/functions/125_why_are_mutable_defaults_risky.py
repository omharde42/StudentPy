"""Question 125: Why are mutable defaults risky?

Level: Standard
Topic: Functions, Scope, and Reuse
Matching explanation: limitless/notes/functions/125_why_are_mutable_defaults_risky.md

Run this example and explain its output.
"""

def greet(name):
    return f"Hello, {name}"
print(greet("Kai"))
