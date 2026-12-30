"""Question: How can Python avoid leaving a half-written configuration file if the process stops during a write?

Solution: The example below shows one safe, practical approach.

Explanation: Write the complete new content to a temporary file in the same directory, flush and close it, then replace the old path with `os.replace`. A same-filesystem replacement is atomic on common local filesystems. Clean up the temporary file if writing fails.

Why useful: Atomic replacement protects important files from partial updates during crashes or interruptions.
"""

import os
import tempfile
from pathlib import Path

def atomic_write(path, text):
    path = Path(path)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=path.parent, delete=False
        ) as file:
            temporary = Path(file.name)
            file.write(text)
            file.flush()
            os.fsync(file.fileno())
        os.replace(temporary, path)
    finally:
        if temporary is not None and temporary.exists():
            temporary.unlink()
