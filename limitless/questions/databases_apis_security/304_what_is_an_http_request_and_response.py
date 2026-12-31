"""Question 304: What is an HTTP request and response?

Level: Standard
Topic: Databases, APIs, Security, and Delivery
Matching explanation: limitless/notes/databases_apis_security/304_what_is_an_http_request_and_response.md

Run this example and explain its output.
"""

from pathlib import Path
base = Path("/safe/root").resolve()
candidate = (base / "report.txt").resolve()
print(candidate.is_relative_to(base))
