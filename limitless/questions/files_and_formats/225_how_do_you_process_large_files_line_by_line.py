"""Question 225: How do you process large files line by line?

Level: Standard
Topic: Files and Data Formats
Matching explanation: limitless/notes/files_and_formats/225_how_do_you_process_large_files_line_by_line.md

Run this example and explain its output.
"""

from pathlib import Path
p = Path("example.txt")
print(p.suffix, p.name)
