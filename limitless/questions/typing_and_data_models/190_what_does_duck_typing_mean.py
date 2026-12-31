"""Question 190: What does duck typing mean?

Level: Important
Topic: Type Hints and Data Models
Matching explanation: limitless/notes/typing_and_data_models/190_what_does_duck_typing_mean.md

Run this example and explain its output.
"""

def label(name: str | None) -> str:
    return name if name is not None else "anonymous"
print(label(None))
