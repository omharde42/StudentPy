"""Question: A browser sends form fields to Python as URL-encoded text. How can Python read and validate those values?

Solution: The example below shows one safe, practical approach.

Explanation: Use `urllib.parse.parse_qs` to decode the submitted key/value pairs. Validate the values after decoding: a received string is still untrusted input and may be empty or outside allowed limits.

Why useful: This is a common boundary between an HTML form and server-side Python code.
"""

from urllib.parse import parse_qs

def parse_signup_form(body):
    fields = parse_qs(body, keep_blank_values=True)
    name = fields.get("name", [""])[0].strip()
    if not name or len(name) > 80:
        raise ValueError("name must contain 1 to 80 characters")
    return {"name": name}

print(parse_signup_form("name=Sam%20Lee"))
