"""Question: Count connected groups of land cells in a grid of 0s and 1s.

Solution: See the implementation below.
Explanation: Start a graph traversal from each unvisited land cell and mark all connected cells.
Why useful: It tests converting a grid to a graph and preventing repeated work.
"""

def count_islands(grid):
    if not grid:
        return 0
    rows, columns = len(grid), len(grid[0])
    visited = set()
    total = 0
    for row in range(rows):
        for column in range(columns):
            if grid[row][column] != 1 or (row, column) in visited:
                continue
            total += 1
            stack = [(row, column)]
            while stack:
                r, c = stack.pop()
                if (r, c) in visited or not (0 <= r < rows and 0 <= c < columns):
                    continue
                if grid[r][c] != 1:
                    continue
                visited.add((r, c))
                stack.extend(((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)))
    return total

print(count_islands([[1, 1, 0], [0, 1, 0], [1, 0, 1]]))
