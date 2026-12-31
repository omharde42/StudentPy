"""Question 235: How do you handle a missing file?

Level: Important
Topic: Files and Data Formats
Matching explanation: limitless/notes/files_and_formats/235_how_do_you_handle_a_missing_file.md

Run this example and explain its output.
"""

import csv, io
s = io.StringIO()
csv.writer(s).writerow(["Ada", 10])
print(s.getvalue().strip())
