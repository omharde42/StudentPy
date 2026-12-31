"""Question 234: Why use csv.writer?

Level: Important
Topic: Files and Data Formats
Matching explanation: limitless/notes/files_and_formats/234_why_use_csv_writer.md

Run this example and explain its output.
"""

import json
print(json.loads(json.dumps({"ok": True}))["ok"])
