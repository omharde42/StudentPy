"""Question 188: What is an Enum useful for?

Level: Standard
Topic: Type Hints and Data Models
Matching explanation: limitless/notes/typing_and_data_models/188_what_is_an_enum_useful_for.md

Run this example and explain its output.
"""

from dataclasses import dataclass, field
@dataclass
class Cart:
    items: list[str] = field(default_factory=list)
print(Cart())
