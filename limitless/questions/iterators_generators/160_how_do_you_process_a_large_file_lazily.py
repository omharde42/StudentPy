"""Question 160: How do you process a large file lazily?

Level: Advanced
Topic: Comprehensions, Iterators, and Generators
Matching explanation: limitless/notes/iterators_generators/160_how_do_you_process_a_large_file_lazily.md

Run this example and explain its output.
"""

from itertools import chain
print(list(chain([1, 2], [3])))
