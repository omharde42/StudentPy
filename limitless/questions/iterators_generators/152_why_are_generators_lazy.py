"""Question 152: Why are generators lazy?

Level: Important
Topic: Comprehensions, Iterators, and Generators
Matching explanation: limitless/notes/iterators_generators/152_why_are_generators_lazy.md

Run this example and explain its output.
"""

from itertools import chain
print(list(chain([1, 2], [3])))
