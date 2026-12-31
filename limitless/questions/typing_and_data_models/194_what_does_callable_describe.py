"""Question 194: What does Callable describe?

Level: Important
Topic: Type Hints and Data Models
Matching explanation: limitless/notes/typing_and_data_models/194_what_does_callable_describe.md

Run this example and explain its output.
"""

def label(name: str | None) -> str:
    return name if name is not None else "anonymous"
print(label(None))
