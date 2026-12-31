"""Question 231: How do you read and write JSON?

Level: Important
Topic: Files and Data Formats
Matching explanation: limitless/notes/files_and_formats/231_how_do_you_read_and_write_json.md

Run this example and explain its output.
"""

import csv, io
s = io.StringIO()
csv.writer(s).writerow(["Ada", 10])
print(s.getvalue().strip())
