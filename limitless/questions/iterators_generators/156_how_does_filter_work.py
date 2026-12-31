"""Question 156: How does filter() work?

Level: Advanced
Topic: Comprehensions, Iterators, and Generators
Matching explanation: limitless/notes/iterators_generators/156_how_does_filter_work.md

Run this example and explain its output.
"""

from itertools import chain
print(list(chain([1, 2], [3])))
