"""Question 198: How do you validate data at runtime?

Level: Advanced
Topic: Type Hints and Data Models
Matching explanation: limitless/notes/typing_and_data_models/198_how_do_you_validate_data_at_runtime.md

Run this example and explain its output.
"""

def label(name: str | None) -> str:
    return name if name is not None else "anonymous"
print(label(None))
