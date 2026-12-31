"""Question 161: What is a class and an instance?

Level: Standard
Topic: Classes and Object-Oriented Python
Matching explanation: limitless/notes/object_oriented/161_what_is_a_class_and_an_instance.md

Run this example and explain its output.
"""

class Dog:
    def __init__(self, name): self.name = name
print(Dog("Pip").name)
