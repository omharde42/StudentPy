"""Question 165: What is a class attribute?

Level: Standard
Topic: Classes and Object-Oriented Python
Matching explanation: limitless/notes/object_oriented/165_what_is_a_class_attribute.md

Run this example and explain its output.
"""

class Dog:
    def __init__(self, name): self.name = name
print(Dog("Pip").name)
