"""Question 229: How do you safely replace a file?

Level: Important
Topic: Files and Data Formats
Matching explanation: limitless/notes/files_and_formats/229_how_do_you_safely_replace_a_file.md

Run this example and explain its output.
"""

from pathlib import Path
p = Path("example.txt")
print(p.suffix, p.name)
