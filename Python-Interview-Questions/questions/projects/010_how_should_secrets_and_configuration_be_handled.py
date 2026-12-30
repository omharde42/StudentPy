"""Question: How should secrets and configuration be handled?

Solution: Keep environment-specific configuration outside source code.
Load credentials from an environment variable or an approved secret manager,
and do not commit them.

```python
import os

def load_api_key():
    return os.environ["SERVICE_API_KEY"]
```

Explanation: Using `os.environ[...]` fails visibly if the required value
is missing. In production, use the platform's secret-management facilities,
restrict access, and rotate exposed credentials.

Why useful: Separating secrets from code reduces the risk of accidental
exposure and makes the same application configurable across environments.
"""
import os

def load_api_key():
    return os.environ["SERVICE_API_KEY"]
