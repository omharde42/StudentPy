"""Question 200: How does typing improve API docs?

Level: Advanced
Topic: Type Hints and Data Models
Matching explanation: limitless/notes/typing_and_data_models/200_how_does_typing_improve_api_docs.md

Run this example and explain its output.
"""

from dataclasses import dataclass, field
@dataclass
class Cart:
    items: list[str] = field(default_factory=list)
print(Cart())
