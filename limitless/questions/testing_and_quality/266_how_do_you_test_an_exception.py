"""Question 266: How do you test an exception?

Level: Standard
Topic: Testing, Debugging, and Code Quality
Matching explanation: limitless/notes/testing_and_quality/266_how_do_you_test_an_exception.md

Run this example and explain its output.
"""

import unittest
class T(unittest.TestCase):
    def test_sum(self): self.assertEqual(sum([1, 2]), 3)
r = unittest.TestResult()
T("test_sum").run(r)
print(r.wasSuccessful())
