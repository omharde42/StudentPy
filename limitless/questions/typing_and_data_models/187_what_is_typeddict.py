"""Question 187: What is TypedDict?

Level: Standard
Topic: Type Hints and Data Models
Matching explanation: limitless/notes/typing_and_data_models/187_what_is_typeddict.md

Run this example and explain its output.
"""

from enum import Enum
class Color(Enum): RED = "red"
print(Color.RED.value)
