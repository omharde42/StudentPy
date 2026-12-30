"""Question: Read a required service URL from an environment variable.

Solution: See the implementation below.
Explanation: Use `os.environ` when the setting is mandatory so missing configuration fails explicitly.
Why useful: It tests configuration hygiene and avoiding environment-specific constants in code.
"""

import os

def service_url():
    return os.environ["SERVICE_URL"]
