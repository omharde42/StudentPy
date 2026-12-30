"""Question: Return all nodes reachable from a starting node using depth-first search.

Solution: See the implementation below.
Explanation: An explicit stack avoids recursion-depth limits and each node is marked when discovered.
Why useful: It tests graph traversal and visited-state management.
"""

def reachable(graph, start):
    visited = set()
    stack = [start]
    while stack:
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        stack.extend(graph.get(node, []))
    return visited

print(sorted(reachable({1: [2], 2: [3], 3: []}, 1)))
