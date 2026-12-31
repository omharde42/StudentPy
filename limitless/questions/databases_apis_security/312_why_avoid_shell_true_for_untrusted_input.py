"""Question 312: Why avoid shell=True for untrusted input?

Level: Important
Topic: Databases, APIs, Security, and Delivery
Matching explanation: limitless/notes/databases_apis_security/312_why_avoid_shell_true_for_untrusted_input.md

Run this example and explain its output.
"""

from pathlib import Path
base = Path("/safe/root").resolve()
candidate = (base / "report.txt").resolve()
print(candidate.is_relative_to(base))
