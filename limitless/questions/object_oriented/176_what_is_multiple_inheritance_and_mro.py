"""Question 176: What is multiple inheritance and MRO?

Level: Advanced
Topic: Classes and Object-Oriented Python
Matching explanation: limitless/notes/object_oriented/176_what_is_multiple_inheritance_and_mro.md

Run this example and explain its output.
"""

class Animal:
    def speak(self): return "sound"
class Cat(Animal):
    def speak(self): return "meow"
print(Cat().speak())
