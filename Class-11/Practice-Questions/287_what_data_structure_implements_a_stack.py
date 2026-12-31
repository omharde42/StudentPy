"""Question 287: What data structure implements a stack?

Level: Standard
Topic: Algorithms and Data Structures
Matching explanation: notes/287_what_data_structure_implements_a_stack.md

Run this example and explain its output.
"""

from collections import deque
q = deque(["first", "second"])
print(q.popleft())
