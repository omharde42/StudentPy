"""Question 222: How do you read UTF-8 text?

Level: Standard
Topic: Files and Data Formats
Matching explanation: limitless/notes/files_and_formats/222_how_do_you_read_utf_8_text.md

Run this example and explain its output.
"""

import json
print(json.loads(json.dumps({"ok": True}))["ok"])
