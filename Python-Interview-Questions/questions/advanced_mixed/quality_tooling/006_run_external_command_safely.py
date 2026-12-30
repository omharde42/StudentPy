"""Question: How should Python pass arguments to an external command without asking a shell to parse a constructed command string?

Solution: The example below shows one safe, practical approach.

Explanation: Pass the executable and each argument as separate list entries to `subprocess.run`, set a timeout, and check the exit code. Avoid `shell=True` for values that may come from users.

Why useful: This reduces command-injection risk and makes failures and time limits explicit when Python integrates with system tools.
"""

import subprocess

def git_version():
    result = subprocess.run(
        ["git", "--version"],
        check=True,
        capture_output=True,
        text=True,
        timeout=5,
    )
    return result.stdout.strip()
