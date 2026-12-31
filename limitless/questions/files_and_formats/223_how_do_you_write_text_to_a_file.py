"""Question 223: How do you write text to a file?

Level: Standard
Topic: Files and Data Formats
Matching explanation: limitless/notes/files_and_formats/223_how_do_you_write_text_to_a_file.md

Run this example and explain its output.
"""

import csv, io
s = io.StringIO()
csv.writer(s).writerow(["Ada", 10])
print(s.getvalue().strip())
