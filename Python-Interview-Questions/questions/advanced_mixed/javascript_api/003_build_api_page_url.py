"""Question: How can Python create an API URL from search text and a page number without breaking special characters?

Solution: The example below shows one safe, practical approach.

Explanation: Use `urllib.parse.urlencode` for query parameters. It encodes spaces, ampersands, and other reserved characters so the server receives the intended values.

Why useful: Query strings are shared by browser JavaScript and Python services. Correct encoding prevents malformed or ambiguous requests.
"""

from urllib.parse import urlencode

def search_url(base_url, phrase, page):
    query = urlencode({"q": phrase, "page": page})
    return f"{base_url}?{query}"

print(search_url("https://example.test/items", "tea & coffee", 2))
