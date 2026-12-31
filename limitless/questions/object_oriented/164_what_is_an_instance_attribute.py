"""Question 164: What is an instance attribute?

Level: Standard
Topic: Classes and Object-Oriented Python
Matching explanation: limitless/notes/object_oriented/164_what_is_an_instance_attribute.md

Run this example and explain its output.
"""

class Animal:
    def speak(self): return "sound"
class Cat(Animal):
    def speak(self): return "meow"
print(Cat().speak())
