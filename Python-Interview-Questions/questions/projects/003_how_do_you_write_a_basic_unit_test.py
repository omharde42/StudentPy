"""Question: How do you write a basic unit test?

Solution: A unit test checks one small behavior against an expected
result. Python includes `unittest`.

```python
import unittest

def add(left, right):
    return left + right

class AddTests(unittest.TestCase):
    def test_adds_two_numbers(self):
        self.assertEqual(add(2, 3), 5)

if __name__ == "__main__":
    unittest.main()
```

Explanation: Tests should be repeatable and isolated. Include normal
cases and meaningful edge cases; avoid depending on live services in a unit
test.

Why useful: Automated tests catch regressions and give teams confidence
to change code.
"""
import unittest

def add(left, right):
    return left + right

class AddTests(unittest.TestCase):
    def test_adds_two_numbers(self):
        self.assertEqual(add(2, 3), 5)

if __name__ == "__main__":
    unittest.main()
