"""Question 184: How do you annotate a list of strings?

Level: Standard
Topic: Type Hints and Data Models
Matching explanation: limitless/notes/typing_and_data_models/184_how_do_you_annotate_a_list_of_strings.md

Run this example and explain its output.
"""

from dataclasses import dataclass, field
@dataclass
class Cart:
    items: list[str] = field(default_factory=list)
print(Cart())
