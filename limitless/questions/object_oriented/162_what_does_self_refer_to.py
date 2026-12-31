"""Question 162: What does self refer to?

Level: Standard
Topic: Classes and Object-Oriented Python
Matching explanation: limitless/notes/object_oriented/162_what_does_self_refer_to.md

Run this example and explain its output.
"""

from dataclasses import dataclass
@dataclass
class Point:
    x: int
    y: int
print(Point(2, 3))
