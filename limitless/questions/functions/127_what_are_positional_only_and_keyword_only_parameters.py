"""Question 127: What are positional-only and keyword-only parameters?

Level: Standard
Topic: Functions, Scope, and Reuse
Matching explanation: limitless/notes/functions/127_what_are_positional_only_and_keyword_only_parameters.md

Run this example and explain its output.
"""

def collect(*items, **options):
    return items, options
print(collect(1, 2, mode="fast"))
