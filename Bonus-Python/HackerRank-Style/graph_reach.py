"""
Problem Statement: For an unweighted undirected graph, find the minimum
number of edges from a start node to every other node.
Class & Topic: Bonus Python | Graphs - Breadth-First Search
Difficulty: Complex
Platform Style: HackerRank-style stdin/stdout
Concepts Used: Graphs, adjacency lists, queue, breadth-first search
Complexity: O(V + E) time and O(V + E) space
"""

from collections import deque
import sys


def shortest_reach(node_count, edges, start):
    if not 1 <= start <= node_count:
        raise ValueError("Start node must be between 1 and node count.")

    graph = [[] for _ in range(node_count + 1)]
    for first, second in edges:
        if not 1 <= first <= node_count or not 1 <= second <= node_count:
            raise ValueError("Every edge endpoint must be a valid node.")
        graph[first].append(second)
        graph[second].append(first)

    distances = [-1] * (node_count + 1)
    distances[start] = 0
    pending = deque([start])

    while pending:
        current = pending.popleft()
        for neighbor in graph[current]:
            if distances[neighbor] == -1:
                distances[neighbor] = distances[current] + 1
                pending.append(neighbor)
    return distances


def main():
    tokens = list(map(int, sys.stdin.buffer.read().split()))
    if not tokens:
        return
    test_count = tokens[0]
    if test_count < 0:
        raise ValueError("Test case count must be non-negative.")
    cursor = 1
    output = []

    for _ in range(test_count):
        if cursor + 2 > len(tokens):
            raise ValueError("Missing graph size or edge count.")
        node_count, edge_count = tokens[cursor:cursor + 2]
        cursor += 2
        edge_end = cursor + edge_count * 2
        if edge_count < 0 or edge_end >= len(tokens):
            raise ValueError("Input does not contain all graph edges and start node.")
        edges = [
            (tokens[index], tokens[index + 1])
            for index in range(cursor, edge_end, 2)
        ]
        start = tokens[edge_end]
        cursor = edge_end + 1
        distances = shortest_reach(node_count, edges, start)
        output.append(" ".join(
            str(distances[node])
            for node in range(1, node_count + 1)
            if node != start
        ))

    if cursor != len(tokens):
        raise ValueError("Unexpected extra values after the test cases.")
    sys.stdout.write("\n".join(output))
    if output:
        sys.stdout.write("\n")


if __name__ == "__main__":
    main()

"""
Sample Input:
1
4 2
1 2
1 3
1

Sample Output:
1 1 -1
"""
