"""Question 192: What is a TypeVar?

Level: Important
Topic: Type Hints and Data Models
Matching explanation: limitless/notes/typing_and_data_models/192_what_is_a_typevar.md

Run this example and explain its output.
"""

from dataclasses import dataclass, field
@dataclass
class Cart:
    items: list[str] = field(default_factory=list)
print(Cart())
