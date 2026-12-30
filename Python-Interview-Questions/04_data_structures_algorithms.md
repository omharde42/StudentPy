# Data Structures and Algorithms — 10 Questions

## 1. What is Big O notation?

**Solution:** Big O describes how an algorithm's resource use grows with
input size, typically time or extra space. For example, a single pass is
`O(n)` and checking every pair is usually `O(n^2)`.

**Explanation:** It describes growth, not exact runtime. Constants and input
distribution can still matter in practice.

**Why useful:** Interviewers expect you to compare approaches and explain
whether they will scale.

## 2. When is a dictionary better than a list?

**Solution:** Use a dictionary when data is naturally keyed and you need
average `O(1)` lookup by key. A list is often better for ordered sequences,
index-based access, or simple iteration.

**Explanation:** A dictionary uses hashing and requires hashable keys. Its
lookup is average constant time, though worst-case behavior can differ.

**Why useful:** The data structure choice often determines whether an
algorithm is practical for large input.

## 3. Implement binary search

**Solution:**

```python
def binary_search(values, target):
    low, high = 0, len(values)
    while low < high:
        middle = (low + high) // 2
        if values[middle] < target:
            low = middle + 1
        else:
            high = middle
    if low < len(values) and values[low] == target:
        return low
    return -1

print(binary_search([1, 3, 5, 7], 5))  # 2
```

**Explanation:** This lower-bound variant halves the search interval each
iteration, then checks whether the target exists. Input must be sorted.
Time is `O(log n)` and extra space is `O(1)`.

**Why useful:** Binary search is efficient, but a carefully maintained
interval prevents common off-by-one errors.

## 4. How can you find whether a list contains a duplicate?

**Solution:**

```python
def has_duplicate(values):
    seen = set()
    for value in values:
        if value in seen:
            return True
        seen.add(value)
    return False
```

**Explanation:** The set tracks values already visited. Expected time is
`O(n)` and extra space is `O(n)`; a sort-based approach can use less
additional memory depending on whether modifying the input is allowed.

**Why useful:** It tests membership lookup and your ability to discuss
time/space trade-offs.

## 5. When would you use a stack?

**Solution:** A stack is a last-in, first-out collection. It is useful for
nested structures, undo history, depth-first search, and bracket matching.

```python
def brackets_match(text):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for character in text:
        if character in "([{":
            stack.append(character)
        elif character in pairs:
            if not stack or stack.pop() != pairs[character]:
                return False
    return not stack
```

**Explanation:** Every closing bracket must match the most recent unmatched
opening bracket. Time and space are `O(n)`.

**Why useful:** Stacks appear in parsing, interpreters, navigation, and
many common coding problems.

## 6. What is a queue, and how should one be implemented in Python?

**Solution:** A queue is first-in, first-out. Use `collections.deque` for
efficient insertion and removal at both ends.

```python
from collections import deque

queue = deque(["first", "second"])
queue.append("third")
next_item = queue.popleft()
```

**Explanation:** Removing the first element of a Python list requires
shifting remaining elements (`O(n)`); `deque.popleft()` is approximately
`O(1)`.

**Why useful:** Queues are used in task scheduling, breadth-first search,
and producer-consumer workflows.

## 7. What is breadth-first search (BFS)?

**Solution:** BFS explores a graph in layers, using a queue. It finds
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

**Explanation:** Mark nodes when enqueuing them so each is added only once.
Time is `O(V + E)` for vertices `V` and edges `E`.

**Why useful:** BFS is useful for route planning, dependency exploration,
and minimum-step problems.

## 8. What is the difference between BFS and DFS?

**Solution:** BFS explores neighbors level by level with a queue. DFS
explores one path deeply before backtracking, using recursion or an explicit
stack.

**Explanation:** BFS finds shortest paths in unweighted graphs. DFS is often
convenient for reachability, cycle checks, and backtracking. Both typically
take `O(V + E)` time with adjacency lists.

**Why useful:** Selecting the traversal based on the requirement avoids
unnecessary complexity and incorrect shortest-path assumptions.

## 9. How does merge sort work?

**Solution:** Merge sort recursively splits a list into halves, sorts each
half, and merges the sorted halves.

**Explanation:** Its time complexity is `O(n log n)` in best, average, and
worst cases. A typical array implementation uses `O(n)` extra space and is
stable when equal items are merged in original order.

**Why useful:** It illustrates divide-and-conquer and helps explain when
predictable worst-case sorting matters.

## 10. What is dynamic programming?

**Solution:** Dynamic programming solves a problem by reusing results of
overlapping subproblems, either by memoizing recursive results or building
answers bottom-up.

```python
def fibonacci(index):
    if index < 0:
        raise ValueError("index must be non-negative")
    previous, current = 0, 1
    for _ in range(index):
        previous, current = current, previous + current
    return previous
```

**Explanation:** The iterative version stores only the two previous values,
so its time is `O(n)` and extra space is `O(1)`. A naive recursive version
repeats work exponentially.

**Why useful:** Dynamic programming is a common way to optimize problems
involving repeated choices, sequences, and overlapping subproblems.
