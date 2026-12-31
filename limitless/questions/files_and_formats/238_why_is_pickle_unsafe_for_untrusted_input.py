"""Question 238: Why is pickle unsafe for untrusted input?

Level: Advanced
Topic: Files and Data Formats
Matching explanation: limitless/notes/files_and_formats/238_why_is_pickle_unsafe_for_untrusted_input.md

Run this example and explain its output.
"""

import json
print(json.loads(json.dumps({"ok": True}))["ok"])
