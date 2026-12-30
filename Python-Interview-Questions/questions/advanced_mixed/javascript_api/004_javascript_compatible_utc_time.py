"""Question: How should Python send a timestamp that JavaScript can interpret consistently in every time zone?

Solution: The example below shows one safe, practical approach.

Explanation: Create a timezone-aware UTC datetime and serialize it in ISO 8601 format with a `Z` suffix. Avoid sending a naive datetime because it does not say which time zone it represents.

Why useful: Browser/server systems may run in different time zones; explicit UTC timestamps prevent offset mistakes.
"""

from datetime import datetime, timezone

def utc_timestamp():
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")

print(utc_timestamp())
