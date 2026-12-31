"""Question 172: What are __str__ and __repr__ for?

Level: Important
Topic: Classes and Object-Oriented Python
Matching explanation: limitless/notes/object_oriented/172_what_are_str_and_repr_for.md

Run this example and explain its output.
"""

class Animal:
    def speak(self): return "sound"
class Cat(Animal):
    def speak(self): return "meow"
print(Cat().speak())
