"""Question 195: What does Any mean?

Level: Important
Topic: Type Hints and Data Models
Matching explanation: limitless/notes/typing_and_data_models/195_what_does_any_mean.md

Run this example and explain its output.
"""

from enum import Enum
class Color(Enum): RED = "red"
print(Color.RED.value)
