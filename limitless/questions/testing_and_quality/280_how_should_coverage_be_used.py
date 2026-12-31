"""Question 280: How should coverage be used?

Level: Advanced
Topic: Testing, Debugging, and Code Quality
Matching explanation: limitless/notes/testing_and_quality/280_how_should_coverage_be_used.md

Run this example and explain its output.
"""

from unittest.mock import Mock
f = Mock(return_value={"ok": True})
print(f()["ok"], f.call_count)
