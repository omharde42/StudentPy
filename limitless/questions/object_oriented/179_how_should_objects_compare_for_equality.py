"""Question 179: How should objects compare for equality?

Level: Advanced
Topic: Classes and Object-Oriented Python
Matching explanation: limitless/notes/object_oriented/179_how_should_objects_compare_for_equality.md

Run this example and explain its output.
"""

class Temp:
    def __init__(self, c): self.c = c
    @property
    def f(self): return self.c * 9 / 5 + 32
print(Temp(0).f)
