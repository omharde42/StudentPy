"""Question 230: How do text and binary modes differ?

Level: Important
Topic: Files and Data Formats
Matching explanation: limitless/notes/files_and_formats/230_how_do_text_and_binary_modes_differ.md

Run this example and explain its output.
"""

import json
print(json.loads(json.dumps({"ok": True}))["ok"])
