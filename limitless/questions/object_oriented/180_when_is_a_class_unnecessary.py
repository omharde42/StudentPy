"""Question 180: When is a class unnecessary?

Level: Advanced
Topic: Classes and Object-Oriented Python
Matching explanation: limitless/notes/object_oriented/180_when_is_a_class_unnecessary.md

Run this example and explain its output.
"""

class Animal:
    def speak(self): return "sound"
class Cat(Animal):
    def speak(self): return "meow"
print(Cat().speak())
