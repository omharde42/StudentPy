"""Question 268: What is mocking useful for?

Level: Standard
Topic: Testing, Debugging, and Code Quality
Matching explanation: limitless/notes/testing_and_quality/268_what_is_mocking_useful_for.md

Run this example and explain its output.
"""

from unittest.mock import Mock
f = Mock(return_value={"ok": True})
print(f()["ok"], f.call_count)
