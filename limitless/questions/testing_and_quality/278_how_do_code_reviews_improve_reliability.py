"""Question 278: How do code reviews improve reliability?

Level: Advanced
Topic: Testing, Debugging, and Code Quality
Matching explanation: limitless/notes/testing_and_quality/278_how_do_code_reviews_improve_reliability.md

Run this example and explain its output.
"""

import unittest
class T(unittest.TestCase):
    def test_sum(self): self.assertEqual(sum([1, 2]), 3)
r = unittest.TestResult()
T("test_sum").run(r)
print(r.wasSuccessful())
