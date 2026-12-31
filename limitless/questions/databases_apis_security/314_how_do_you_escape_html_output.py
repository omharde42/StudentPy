"""Question 314: How do you escape HTML output?

Level: Important
Topic: Databases, APIs, Security, and Delivery
Matching explanation: limitless/notes/databases_apis_security/314_how_do_you_escape_html_output.md

Run this example and explain its output.
"""

from urllib.parse import urlparse
print(urlparse("https://example.com/a").hostname)
