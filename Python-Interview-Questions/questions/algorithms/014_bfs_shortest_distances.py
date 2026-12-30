"""Question: Find shortest path distances from a start node in an unweighted graph.

Solution: See the implementation below.
Explanation: Breadth-first search visits each node once in layers using a queue.
Why useful: It tests graph traversal and the shortest-path property of BFS on unweighted graphs.
"""

from collections import deque

def shortest_distances(graph, start):
    distance = {start: 0}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for neighbor in graph.get(node, []):
            if neighbor not in distance:
                distance[neighbor] = distance[node] + 1
                queue.append(neighbor)
    return distance

print(shortest_distances({"a": ["b"], "b": ["a", "c"], "c": ["b"]}, "a"))
