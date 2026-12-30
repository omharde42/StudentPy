"""Question: What is dynamic programming?

Solution: Dynamic programming solves a problem by reusing results of
overlapping subproblems, either by memoizing recursive results or building
answers bottom-up.

```python
def fibonacci(index):
    if index < 0:
        raise ValueError("index must be non-negative")
    previous, current = 0, 1
    for _ in range(index):
        previous, current = current, previous + current
    return previous
```

Explanation: The iterative version stores only the two previous values,
so its time is `O(n)` and extra space is `O(1)`. A naive recursive version
repeats work exponentially.

Why useful: Dynamic programming is a common way to optimize problems
involving repeated choices, sequences, and overlapping subproblems.
"""
def fibonacci(index):
    if index < 0:
        raise ValueError("index must be non-negative")
    previous, current = 0, 1
    for _ in range(index):
        previous, current = current, previous + current
    return previous
