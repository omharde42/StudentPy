"""Question: What is breadth-first search (BFS)?

Solution: BFS explores a graph in layers, using a queue. It finds
shortest path lengths in an unweighted graph.

```python
from collections import deque

def distances(graph, start):
    result = {start: 0}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for neighbor in graph.get(node, []):
            if neighbor not in result:
                result[neighbor] = result[node] + 1
                queue.append(neighbor)
    return result
```

Explanation: Mark nodes when enqueuing them so each is added only once.
Time is `O(V + E)` for vertices `V` and edges `E`.

Why useful: BFS is useful for route planning, dependency exploration,
and minimum-step problems.
"""
from collections import deque

def distances(graph, start):
    result = {start: 0}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for neighbor in graph.get(node, []):
            if neighbor not in result:
                result[neighbor] = result[node] + 1
                queue.append(neighbor)
    return result
