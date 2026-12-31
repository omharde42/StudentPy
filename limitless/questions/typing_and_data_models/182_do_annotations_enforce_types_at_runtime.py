"""Question 182: Do annotations enforce types at runtime?

Level: Standard
Topic: Type Hints and Data Models
Matching explanation: limitless/notes/typing_and_data_models/182_do_annotations_enforce_types_at_runtime.md

Run this example and explain its output.
"""

def label(name: str | None) -> str:
    return name if name is not None else "anonymous"
print(label(None))
