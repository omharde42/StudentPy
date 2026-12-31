"""Question 168: What is method overriding?

Level: Standard
Topic: Classes and Object-Oriented Python
Matching explanation: limitless/notes/object_oriented/168_what_is_method_overriding.md

Run this example and explain its output.
"""

class Animal:
    def speak(self): return "sound"
class Cat(Animal):
    def speak(self): return "meow"
print(Cat().speak())
