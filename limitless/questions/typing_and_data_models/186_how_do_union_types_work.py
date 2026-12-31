"""Question 186: How do union types work?

Level: Standard
Topic: Type Hints and Data Models
Matching explanation: limitless/notes/typing_and_data_models/186_how_do_union_types_work.md

Run this example and explain its output.
"""

def label(name: str | None) -> str:
    return name if name is not None else "anonymous"
print(label(None))
