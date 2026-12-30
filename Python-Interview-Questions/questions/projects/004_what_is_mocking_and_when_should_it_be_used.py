"""Question: What is mocking, and when should it be used?

Solution: Mocking replaces a dependency with a controlled test double so
the test can focus on the code being tested.

```python
from unittest.mock import Mock

notifier = Mock()
notifier.send("Order placed")
notifier.send.assert_called_once_with("Order placed")
```

Explanation: Mock external boundaries such as email, a clock, or a
network client when isolation is important. Do not mock every internal
function; tests that mirror implementation details become brittle.

Why useful: Mocking enables fast, deterministic tests without contacting
external systems or causing real side effects.
"""
from unittest.mock import Mock

notifier = Mock()
notifier.send("Order placed")
notifier.send.assert_called_once_with("Order placed")
