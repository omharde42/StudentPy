"""Question 143: How do iter() and next() differ?

Level: Standard
Topic: Comprehensions, Iterators, and Generators
Matching explanation: limitless/notes/iterators_generators/143_how_do_iter_and_next_differ.md

Run this example and explain its output.
"""

values = iter(["a", "b"])
print(next(values), next(values))
