"""Question 173: How do properties control access?

Level: Important
Topic: Classes and Object-Oriented Python
Matching explanation: limitless/notes/object_oriented/173_how_do_properties_control_access.md

Run this example and explain its output.
"""

class Dog:
    def __init__(self, name): self.name = name
print(Dog("Pip").name)
