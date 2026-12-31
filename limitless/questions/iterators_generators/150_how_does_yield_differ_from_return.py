"""Question 150: How does yield differ from return?

Level: Important
Topic: Comprehensions, Iterators, and Generators
Matching explanation: limitless/notes/iterators_generators/150_how_does_yield_differ_from_return.md

Run this example and explain its output.
"""

def countdown(n):
    while n:
        yield n
        n -= 1
print(list(countdown(3)))
