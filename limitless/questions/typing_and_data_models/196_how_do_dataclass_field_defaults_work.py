"""Question 196: How do dataclass field defaults work?

Level: Advanced
Topic: Type Hints and Data Models
Matching explanation: limitless/notes/typing_and_data_models/196_how_do_dataclass_field_defaults_work.md

Run this example and explain its output.
"""

from dataclasses import dataclass, field
@dataclass
class Cart:
    items: list[str] = field(default_factory=list)
print(Cart())
