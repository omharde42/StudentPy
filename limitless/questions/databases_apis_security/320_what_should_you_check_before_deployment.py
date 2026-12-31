"""Question 320: What should you check before deployment?

Level: Advanced
Topic: Databases, APIs, Security, and Delivery
Matching explanation: limitless/notes/databases_apis_security/320_what_should_you_check_before_deployment.md

Run this example and explain its output.
"""

from pathlib import Path
base = Path("/safe/root").resolve()
candidate = (base / "report.txt").resolve()
print(candidate.is_relative_to(base))
