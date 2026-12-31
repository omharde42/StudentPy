"""Question 199: What is structural subtyping?

Level: Advanced
Topic: Type Hints and Data Models
Matching explanation: limitless/notes/typing_and_data_models/199_what_is_structural_subtyping.md

Run this example and explain its output.
"""

from enum import Enum
class Color(Enum): RED = "red"
print(Color.RED.value)
