"""Question 306: How do you parse JSON responses?

Level: Standard
Topic: Databases, APIs, Security, and Delivery
Matching explanation: limitless/notes/databases_apis_security/306_how_do_you_parse_json_responses.md

Run this example and explain its output.
"""

from urllib.parse import urlparse
print(urlparse("https://example.com/a").hostname)
