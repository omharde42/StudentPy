"""Question 174: What is a dataclass?

Level: Important
Topic: Classes and Object-Oriented Python
Matching explanation: limitless/notes/object_oriented/174_what_is_a_dataclass.md

Run this example and explain its output.
"""

from dataclasses import dataclass
@dataclass
class Point:
    x: int
    y: int
print(Point(2, 3))
