"""Question 185: How do you describe a value that may be None?

Level: Standard
Topic: Type Hints and Data Models
Matching explanation: limitless/notes/typing_and_data_models/185_how_do_you_describe_a_value_that_may_be_none.md

Run this example and explain its output.
"""

def total(values: list[int]) -> int:
    return sum(values)
print(total([2, 4]))
