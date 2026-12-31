"""Question 264: What are pytest test functions?

Level: Standard
Topic: Testing, Debugging, and Code Quality
Matching explanation: limitless/notes/testing_and_quality/264_what_are_pytest_test_functions.md

Run this example and explain its output.
"""

from unittest.mock import Mock
f = Mock(return_value={"ok": True})
print(f()["ok"], f.call_count)
