"""Question 193: What are generics?

Level: Important
Topic: Type Hints and Data Models
Matching explanation: limitless/notes/typing_and_data_models/193_what_are_generics.md

Run this example and explain its output.
"""

def total(values: list[int]) -> int:
    return sum(values)
print(total([2, 4]))
