"""Question 159: Why is an iterator consumed once?

Level: Advanced
Topic: Comprehensions, Iterators, and Generators
Matching explanation: limitless/notes/iterators_generators/159_why_is_an_iterator_consumed_once.md

Run this example and explain its output.
"""

values = iter(["a", "b"])
print(next(values), next(values))
