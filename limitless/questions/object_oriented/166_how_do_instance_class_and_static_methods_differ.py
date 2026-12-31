"""Question 166: How do instance, class, and static methods differ?

Level: Standard
Topic: Classes and Object-Oriented Python
Matching explanation: limitless/notes/object_oriented/166_how_do_instance_class_and_static_methods_differ.md

Run this example and explain its output.
"""

from dataclasses import dataclass
@dataclass
class Point:
    x: int
    y: int
print(Point(2, 3))
