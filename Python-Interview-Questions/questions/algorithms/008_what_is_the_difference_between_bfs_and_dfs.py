"""Question: What is the difference between BFS and DFS?

Solution: BFS explores neighbors level by level with a queue. DFS
explores one path deeply before backtracking, using recursion or an explicit
stack.

Explanation: BFS finds shortest paths in unweighted graphs. DFS is often
convenient for reachability, cycle checks, and backtracking. Both typically
take `O(V + E)` time with adjacency lists.

Why useful: Selecting the traversal based on the requirement avoids
unnecessary complexity and incorrect shortest-path assumptions.
"""
