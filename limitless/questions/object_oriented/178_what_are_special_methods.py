"""Question 178: What are special methods?

Level: Advanced
Topic: Classes and Object-Oriented Python
Matching explanation: limitless/notes/object_oriented/178_what_are_special_methods.md

Run this example and explain its output.
"""

from dataclasses import dataclass
@dataclass
class Point:
    x: int
    y: int
print(Point(2, 3))
