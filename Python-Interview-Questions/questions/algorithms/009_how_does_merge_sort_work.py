"""Question: How does merge sort work?

Solution: Merge sort recursively splits a list into halves, sorts each
half, and merges the sorted halves.

Explanation: Its time complexity is `O(n log n)` in best, average, and
worst cases. A typical array implementation uses `O(n)` extra space and is
stable when equal items are merged in original order.

Why useful: It illustrates divide-and-conquer and helps explain when
predictable worst-case sorting matters.
"""
