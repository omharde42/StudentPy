"""Question 146: How do set and dict comprehensions work?

Level: Standard
Topic: Comprehensions, Iterators, and Generators
Matching explanation: limitless/notes/iterators_generators/146_how_do_set_and_dict_comprehensions_work.md

Run this example and explain its output.
"""

def countdown(n):
    while n:
        yield n
        n -= 1
print(list(countdown(3)))
