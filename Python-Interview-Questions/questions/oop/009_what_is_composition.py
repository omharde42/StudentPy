"""Question: What is composition?

Solution: Composition builds an object from other objects that it
contains or delegates work to.

```python
class EmailNotifier:
    def send(self, message):
        print(f"Sending: {message}")

class OrderService:
    def __init__(self, notifier):
        self.notifier = notifier

    def complete(self):
        self.notifier.send("Order completed")
```

Explanation: `OrderService` can use different notifier implementations
without inheriting from them. This also makes test doubles easy to inject.

Why useful: Composition supports flexible designs and reduces coupling
between application components.
"""
class EmailNotifier:
    def send(self, message):
        print(f"Sending: {message}")

class OrderService:
    def __init__(self, notifier):
        self.notifier = notifier

    def complete(self):
        self.notifier.send("Order completed")
