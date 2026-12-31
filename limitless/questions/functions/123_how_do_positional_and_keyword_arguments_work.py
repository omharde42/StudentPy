"""Question 123: How do positional and keyword arguments work?

Level: Standard
Topic: Functions, Scope, and Reuse
Matching explanation: limitless/notes/functions/123_how_do_positional_and_keyword_arguments_work.md

Run this example and explain its output.
"""

def collect(*items, **options):
    return items, options
print(collect(1, 2, mode="fast"))
