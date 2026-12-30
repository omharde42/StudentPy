"""Question: What is the difference between an iterable and an iterator?

Solution: An iterable can provide an iterator, usually through
`iter(value)`. An iterator produces values one at a time through `next()` and
remembers its current position.

```python
numbers = [1, 2, 3]       # iterable
iterator = iter(numbers)  # iterator
print(next(iterator))    # 1
```

Explanation: A `for` loop obtains an iterator from an iterable and keeps
requesting values until it is exhausted.

Why useful: Understanding the protocol helps when working with generators,
large files, database results, and lazy pipelines.
"""
numbers = [1, 2, 3]       # iterable
iterator = iter(numbers)  # iterator
print(next(iterator))    # 1
