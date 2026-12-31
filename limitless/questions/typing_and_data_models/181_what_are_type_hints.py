"""Question 181: What are type hints?

Level: Standard
Topic: Type Hints and Data Models
Matching explanation: limitless/notes/typing_and_data_models/181_what_are_type_hints.md

Run this example and explain its output.
"""

def total(values: list[int]) -> int:
    return sum(values)
print(total([2, 4]))
