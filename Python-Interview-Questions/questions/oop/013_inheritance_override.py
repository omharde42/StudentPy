"""Question: Create a subclass that overrides a base-class method.

Solution: See the implementation below.
Explanation: Use inheritance for a true “is-a” relationship and override the shared behavior.
Why useful: It tests method resolution and polymorphic use of related types.
"""

class Notification:
    def send(self, message):
        return f"Notification: {message}"

class EmailNotification(Notification):
    def send(self, message):
        return f"Email: {message}"

print(EmailNotification().send("Welcome"))
