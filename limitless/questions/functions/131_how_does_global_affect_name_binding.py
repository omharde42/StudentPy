"""Question 131: How does global affect name binding?

Level: Important
Topic: Functions, Scope, and Reuse
Matching explanation: limitless/notes/functions/131_how_does_global_affect_name_binding.md

Run this example and explain its output.
"""

def collect(*items, **options):
    return items, options
print(collect(1, 2, mode="fast"))
