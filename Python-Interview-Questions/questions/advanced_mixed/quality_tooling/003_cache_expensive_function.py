"""Question: How can Python avoid repeating an expensive pure calculation for the same input?

Solution: The example below shows one safe, practical approach.

Explanation: Use `functools.lru_cache` when the function’s output depends only on its arguments and the arguments are hashable. Do not cache functions that read changing data unless you also define when their cache becomes invalid.

Why useful: Caching can improve performance, but correctness depends on understanding whether results can become stale.
"""

from functools import lru_cache

@lru_cache(maxsize=128)
def count_paths(steps):
    if steps < 0:
        return 0
    if steps <= 1:
        return 1
    return count_paths(steps - 1) + count_paths(steps - 2)

print(count_paths(10))
