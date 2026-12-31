"""Question 191: How does Literal narrow allowed values?

Level: Important
Topic: Type Hints and Data Models
Matching explanation: limitless/notes/typing_and_data_models/191_how_does_literal_narrow_allowed_values.md

Run this example and explain its output.
"""

from enum import Enum
class Color(Enum): RED = "red"
print(Color.RED.value)
