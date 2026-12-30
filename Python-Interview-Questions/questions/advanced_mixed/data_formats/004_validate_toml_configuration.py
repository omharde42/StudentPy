"""Question: How can Python read a TOML settings file and check that required values have the right types?

Solution: The example below shows one safe, practical approach.

Explanation: Parse TOML with `tomllib` (Python 3.11+) and validate the shape explicitly. Parsing only proves the text is valid TOML; it does not prove that the application’s required settings exist.

Why useful: Separating syntax parsing from application validation gives clearer startup errors for configuration mistakes.
"""

import tomllib

def load_settings(text):
    settings = tomllib.loads(text)
    service = settings.get("service")
    if not isinstance(service, dict):
        raise ValueError("[service] section is required")
    if not isinstance(service.get("port"), int):
        raise ValueError("service.port must be an integer")
    return settings

print(load_settings("[service]\nport = 8080"))
