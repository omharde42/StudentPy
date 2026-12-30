"""Question: Return the k most common values in a sequence.

Solution: See the implementation below.
Explanation: Count values with Counter and select the k most common entries.
Why useful: It tests frequency maps and standard-library tools that simplify common data tasks.
"""

from collections import Counter

def top_k(values, count):
    if count < 0:
        raise ValueError("count must be non-negative")
    return [value for value, _ in Counter(values).most_common(count)]

print(top_k([1, 1, 1, 2, 2, 3], 2))
