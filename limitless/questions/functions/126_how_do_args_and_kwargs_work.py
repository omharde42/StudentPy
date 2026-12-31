"""Question 126: How do *args and **kwargs work?

Level: Standard
Topic: Functions, Scope, and Reuse
Matching explanation: limitless/notes/functions/126_how_do_args_and_kwargs_work.md

Run this example and explain its output.
"""

def add(a, b=0):
    return a + b
print(add(4), add(4, 3))
