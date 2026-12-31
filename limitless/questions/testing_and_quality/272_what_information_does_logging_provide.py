"""Question 272: What information does logging provide?

Level: Important
Topic: Testing, Debugging, and Code Quality
Matching explanation: limitless/notes/testing_and_quality/272_what_information_does_logging_provide.md

Run this example and explain its output.
"""

from unittest.mock import Mock
f = Mock(return_value={"ok": True})
print(f()["ok"], f.call_count)
