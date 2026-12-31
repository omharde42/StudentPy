"""Question 239: How do you create temporary files?

Level: Advanced
Topic: Files and Data Formats
Matching explanation: limitless/notes/files_and_formats/239_how_do_you_create_temporary_files.md

Run this example and explain its output.
"""

import csv, io
s = io.StringIO()
csv.writer(s).writerow(["Ada", 10])
print(s.getvalue().strip())
