"""Question 221: Why open files with a context manager?

Level: Standard
Topic: Files and Data Formats
Matching explanation: limitless/notes/files_and_formats/221_why_open_files_with_a_context_manager.md

Run this example and explain its output.
"""

from pathlib import Path
p = Path("example.txt")
print(p.suffix, p.name)
