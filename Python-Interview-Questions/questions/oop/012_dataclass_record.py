"""Question: Represent a student record with a dataclass.

Solution: See the implementation below.
Explanation: Use `@dataclass` to generate an initializer and representation for a small data-focused type.
Why useful: It demonstrates using standard-library tools instead of hand-writing repetitive methods.
"""

from dataclasses import dataclass

@dataclass
class StudentRecord:
    name: str
    grade: int

student = StudentRecord("Nia", 11)
print(student)
