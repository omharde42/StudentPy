"""Question 142: What is an iterator?

Level: Standard
Topic: Comprehensions, Iterators, and Generators
Matching explanation: limitless/notes/iterators_generators/142_what_is_an_iterator.md

Run this example and explain its output.
"""

def countdown(n):
    while n:
        yield n
        n -= 1
print(list(countdown(3)))
