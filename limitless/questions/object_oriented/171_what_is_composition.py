"""Question 171: What is composition?

Level: Important
Topic: Classes and Object-Oriented Python
Matching explanation: limitless/notes/object_oriented/171_what_is_composition.md

Run this example and explain its output.
"""

class Temp:
    def __init__(self, c): self.c = c
    @property
    def f(self): return self.c * 9 / 5 + 32
print(Temp(0).f)
