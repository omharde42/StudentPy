"""Question 158: How does itertools.islice() limit iteration?

Level: Advanced
Topic: Comprehensions, Iterators, and Generators
Matching explanation: limitless/notes/iterators_generators/158_how_does_itertools_islice_limit_iteration.md

Run this example and explain its output.
"""

def countdown(n):
    while n:
        yield n
        n -= 1
print(list(countdown(3)))
