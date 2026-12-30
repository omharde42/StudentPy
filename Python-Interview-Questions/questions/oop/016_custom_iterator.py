"""Question: Implement an iterator that counts upward to a limit.

Solution: See the implementation below.
Explanation: An iterator returns itself from `__iter__` and raises `StopIteration` after its final value.
Why useful: It tests Python iteration protocols that also power loops and lazy processing.
"""

class Counter:
    def __init__(self, limit):
        self.limit = limit
        self.current = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.current >= self.limit:
            raise StopIteration
        self.current += 1
        return self.current

print(list(Counter(3)))
