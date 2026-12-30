"""Question: Write a unit test for a function that doubles a value.

Solution: See the implementation below.
Explanation: Use unittest assertions to compare a function result with its expected value.
Why useful: It tests repeatable verification and separation of behavior from implementation.
"""

import unittest

def double(value):
    return value * 2

class DoubleTests(unittest.TestCase):
    def test_positive_value(self):
        self.assertEqual(double(4), 8)

if __name__ == "__main__":
    unittest.main()
