"""Question 228: How can you create a directory tree?

Level: Standard
Topic: Files and Data Formats
Matching explanation: limitless/notes/files_and_formats/228_how_can_you_create_a_directory_tree.md

Run this example and explain its output.
"""

from pathlib import Path
print(Path("a") / "b.txt")
