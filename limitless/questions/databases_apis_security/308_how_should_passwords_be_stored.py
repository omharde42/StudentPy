"""Question 308: How should passwords be stored?

Level: Standard
Topic: Databases, APIs, Security, and Delivery
Matching explanation: limitless/notes/databases_apis_security/308_how_should_passwords_be_stored.md

Run this example and explain its output.
"""

from pathlib import Path
base = Path("/safe/root").resolve()
candidate = (base / "report.txt").resolve()
print(candidate.is_relative_to(base))
