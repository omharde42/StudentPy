"""Question 154: How do you create a custom iterator?

Level: Important
Topic: Comprehensions, Iterators, and Generators
Matching explanation: limitless/notes/iterators_generators/154_how_do_you_create_a_custom_iterator.md

Run this example and explain its output.
"""

def countdown(n):
    while n:
        yield n
        n -= 1
print(list(countdown(3)))
