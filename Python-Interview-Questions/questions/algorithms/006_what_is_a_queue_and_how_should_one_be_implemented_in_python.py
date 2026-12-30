"""Question: What is a queue, and how should one be implemented in Python?

Solution: A queue is first-in, first-out. Use `collections.deque` for
efficient insertion and removal at both ends.

```python
from collections import deque

queue = deque(["first", "second"])
queue.append("third")
next_item = queue.popleft()
```

Explanation: Removing the first element of a Python list requires
shifting remaining elements (`O(n)`); `deque.popleft()` is approximately
`O(1)`.

Why useful: Queues are used in task scheduling, breadth-first search,
and producer-consumer workflows.
"""
from collections import deque

queue = deque(["first", "second"])
queue.append("third")
next_item = queue.popleft()
