"""Question 167: What is inheritance?

Level: Standard
Topic: Classes and Object-Oriented Python
Matching explanation: limitless/notes/object_oriented/167_what_is_inheritance.md

Run this example and explain its output.
"""

class Temp:
    def __init__(self, c): self.c = c
    @property
    def f(self): return self.c * 9 / 5 + 32
print(Temp(0).f)
