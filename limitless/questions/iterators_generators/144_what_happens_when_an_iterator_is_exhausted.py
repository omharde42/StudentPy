"""Question 144: What happens when an iterator is exhausted?

Level: Standard
Topic: Comprehensions, Iterators, and Generators
Matching explanation: limitless/notes/iterators_generators/144_what_happens_when_an_iterator_is_exhausted.md

Run this example and explain its output.
"""

from itertools import chain
print(list(chain([1, 2], [3])))
