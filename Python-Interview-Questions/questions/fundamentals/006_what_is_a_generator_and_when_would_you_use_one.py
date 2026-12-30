"""Question: What is a generator, and when would you use one?

Solution: A generator is an iterator that yields values on demand. A
generator function uses `yield`.

```python
def squares(limit):
    for number in range(limit):
        yield number * number
```

Explanation: Unlike building a full list, this retains only the current
state and the next value. The generator is consumed as it is iterated.

Why useful: Generators can process large data streams with low memory use
and make pipelines easier to compose.
"""
def squares(limit):
    for number in range(limit):
        yield number * number
