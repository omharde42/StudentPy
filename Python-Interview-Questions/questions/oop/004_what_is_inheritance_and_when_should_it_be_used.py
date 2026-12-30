"""Question: What is inheritance, and when should it be used?

Solution: Inheritance lets a subclass extend or specialize a base class.
Use it when the subclass truly is a kind of the base class and can honor its
expected behavior.

Explanation: In Python, `super()` delegates to the next class in the
method resolution order. Favor composition when an object merely uses
another object rather than being a specialized form of it.

Why useful: Interviewers look for appropriate reuse without brittle or
overly deep class hierarchies.
"""
