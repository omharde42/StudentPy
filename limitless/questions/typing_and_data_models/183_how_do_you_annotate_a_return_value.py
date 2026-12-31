"""Question 183: How do you annotate a return value?

Level: Standard
Topic: Type Hints and Data Models
Matching explanation: limitless/notes/typing_and_data_models/183_how_do_you_annotate_a_return_value.md

Run this example and explain its output.
"""

from enum import Enum
class Color(Enum): RED = "red"
print(Color.RED.value)
