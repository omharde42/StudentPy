"""Question 274: What are logging levels?

Level: Important
Topic: Testing, Debugging, and Code Quality
Matching explanation: limitless/notes/testing_and_quality/274_what_are_logging_levels.md

Run this example and explain its output.
"""

import unittest
class T(unittest.TestCase):
    def test_sum(self): self.assertEqual(sum([1, 2]), 3)
r = unittest.TestResult()
T("test_sum").run(r)
print(r.wasSuccessful())
