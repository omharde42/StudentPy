"""Question: Build a service that uses an injected notifier instead of inheriting from it.

Solution: See the implementation below.
Explanation: Composition stores a collaborator and delegates the notification operation.
Why useful: It demonstrates loose coupling and makes implementations replaceable in tests.
"""

class ConsoleNotifier:
    def send(self, message):
        return f"sent: {message}"

class OrderService:
    def __init__(self, notifier):
        self.notifier = notifier

    def complete(self):
        return self.notifier.send("order completed")

print(OrderService(ConsoleNotifier()).complete())
