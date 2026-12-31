"""Question 163: How does __init__ initialize an object?

Level: Standard
Topic: Classes and Object-Oriented Python
Matching explanation: limitless/notes/object_oriented/163_how_does_init_initialize_an_object.md

Run this example and explain its output.
"""

class Temp:
    def __init__(self, c): self.c = c
    @property
    def f(self): return self.c * 9 / 5 + 32
print(Temp(0).f)
