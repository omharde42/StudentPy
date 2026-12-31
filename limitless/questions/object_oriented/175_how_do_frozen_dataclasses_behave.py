"""Question 175: How do frozen dataclasses behave?

Level: Important
Topic: Classes and Object-Oriented Python
Matching explanation: limitless/notes/object_oriented/175_how_do_frozen_dataclasses_behave.md

Run this example and explain its output.
"""

class Temp:
    def __init__(self, c): self.c = c
    @property
    def f(self): return self.c * 9 / 5 + 32
print(Temp(0).f)
