"""Question 227: How do you check whether a path exists?

Level: Standard
Topic: Files and Data Formats
Matching explanation: limitless/notes/files_and_formats/227_how_do_you_check_whether_a_path_exists.md

Run this example and explain its output.
"""

import csv, io
s = io.StringIO()
csv.writer(s).writerow(["Ada", 10])
print(s.getvalue().strip())
