"""Question 291: How do you detect duplicates efficiently?

Level: Important
Topic: Algorithms and Data Structures
Matching explanation: limitless/notes/algorithms_and_structures/291_how_do_you_detect_duplicates_efficiently.md

Run this example and explain its output.
"""

from collections import deque
q = deque(["first", "second"])
print(q.popleft())
