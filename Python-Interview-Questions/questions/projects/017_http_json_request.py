"""Question: Make a timeout-bounded GET request and decode its JSON response.

Solution: See the implementation below.
Explanation: Use urllib with a timeout and a context manager; callers should handle network and HTTP exceptions.
Why useful: It tests API integration, resource cleanup, and failure awareness. Run only with an approved endpoint.
"""

from urllib.request import urlopen
import json

def get_json(url):
    with urlopen(url, timeout=5) as response:
        return json.load(response)
