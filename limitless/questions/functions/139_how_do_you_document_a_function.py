"""Question 139: How do you document a function?

Level: Advanced
Topic: Functions, Scope, and Reuse
Matching explanation: limitless/notes/functions/139_how_do_you_document_a_function.md

Run this example and explain its output.
"""

def collect(*items, **options):
    return items, options
print(collect(1, 2, mode="fast"))
