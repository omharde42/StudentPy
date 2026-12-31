"""Question 237: How do you inspect file metadata?

Level: Advanced
Topic: Files and Data Formats
Matching explanation: limitless/notes/files_and_formats/237_how_do_you_inspect_file_metadata.md

Run this example and explain its output.
"""

from pathlib import Path
p = Path("example.txt")
print(p.suffix, p.name)
