"""Question 148: When should a loop replace a nested comprehension?

Level: Standard
Topic: Comprehensions, Iterators, and Generators
Matching explanation: limitless/notes/iterators_generators/148_when_should_a_loop_replace_a_nested_comprehension.md

Run this example and explain its output.
"""

from itertools import chain
print(list(chain([1, 2], [3])))
