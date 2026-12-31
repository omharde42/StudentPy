"""Question 316: What is dependency pinning?

Level: Advanced
Topic: Databases, APIs, Security, and Delivery
Matching explanation: limitless/notes/databases_apis_security/316_what_is_dependency_pinning.md

Run this example and explain its output.
"""

from pathlib import Path
base = Path("/safe/root").resolve()
candidate = (base / "report.txt").resolve()
print(candidate.is_relative_to(base))
