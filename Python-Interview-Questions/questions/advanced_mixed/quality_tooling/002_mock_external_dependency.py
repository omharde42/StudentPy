"""Question: How can a unit test check Python code that depends on a web client without contacting the real service?

Solution: The example below shows one safe, practical approach.

Explanation: Pass the client into the function, then use a small mock in the test. The test can control the returned value and verify the function asked for the expected resource.

Why useful: Dependency injection and focused mocks make tests quick and repeatable without network access.
"""

from unittest.mock import Mock

def load_profile(client, user_id):
    return client.get_profile(user_id)

client = Mock()
client.get_profile.return_value = {"name": "Nia"}
result = load_profile(client, 7)
client.get_profile.assert_called_once_with(7)
print(result)
