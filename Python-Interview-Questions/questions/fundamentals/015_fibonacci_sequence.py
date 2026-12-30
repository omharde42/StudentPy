"""Question: Generate the first n Fibonacci numbers iteratively.

Solution: See the implementation below.
Explanation: Carry the previous two values forward so each term is computed once.
Why useful: It tests loops and efficient state updates without recursive call overhead.
"""

def fibonacci_terms(count):
    if count < 0:
        raise ValueError("count must be non-negative")
    result = []
    previous, current = 0, 1
    for _ in range(count):
        result.append(previous)
        previous, current = current, previous + current
    return result

print(fibonacci_terms(7))
