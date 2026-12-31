"""Question 170: What is polymorphism?

Level: Important
Topic: Classes and Object-Oriented Python
Matching explanation: limitless/notes/object_oriented/170_what_is_polymorphism.md

Run this example and explain its output.
"""

from dataclasses import dataclass
@dataclass
class Point:
    x: int
    y: int
print(Point(2, 3))
