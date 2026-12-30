"""Question: What is a REST API, and how can Python call one?

Solution: A REST-style API exposes resources over HTTP using methods
such as `GET` and `POST`. Python's standard library can make a simple request.

```python
from urllib.request import urlopen
import json

def fetch_json(url):
    with urlopen(url, timeout=10) as response:
        return json.load(response)
```

Explanation: A real client should also handle expected HTTP/network
errors, respect the API's authentication and rate limits, and validate the
response shape. Never place private credentials in source code.

Why useful: Integrations with external services are common, and the
question checks understanding of HTTP, JSON, timeouts, and failures.
"""
from urllib.request import urlopen
import json

def fetch_json(url):
    with urlopen(url, timeout=10) as response:
        return json.load(response)
