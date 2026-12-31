"""Question 135: What is recursion and its base case?

Level: Important
Topic: Functions, Scope, and Reuse
Matching explanation: limitless/notes/functions/135_what_is_recursion_and_its_base_case.md

Run this example and explain its output.
"""

def collect(*items, **options):
    return items, options
print(collect(1, 2, mode="fast"))
