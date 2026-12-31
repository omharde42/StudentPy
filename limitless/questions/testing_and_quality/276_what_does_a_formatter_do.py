"""Question 276: What does a formatter do?

Level: Advanced
Topic: Testing, Debugging, and Code Quality
Matching explanation: limitless/notes/testing_and_quality/276_what_does_a_formatter_do.md

Run this example and explain its output.
"""

from unittest.mock import Mock
f = Mock(return_value={"ok": True})
print(f()["ok"], f.call_count)
