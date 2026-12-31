# Question 278: How do code reviews improve reliability?

**Level:** Advanced
**Topic:** Testing, Debugging, and Code Quality

## Explanation

Tests make behavior repeatable and catch regressions. Isolate dependencies where useful, test edge cases, and make failures observable through useful exceptions and logs instead of scattered print calls.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/testing_and_quality/278_how_do_code_reviews_improve_reliability.py) contains this runnable example:

```python
import unittest
class T(unittest.TestCase):
    def test_sum(self): self.assertEqual(sum([1, 2]), 3)
r = unittest.TestResult()
T("test_sum").run(r)
print(r.wasSuccessful())
```

**Output:**

```text
True
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
