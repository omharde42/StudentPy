"""Question: Count files with a requested suffix in one directory.

Solution: See the implementation below.
Explanation: Use pathlib to iterate directory entries and compare suffixes case-insensitively.
Why useful: It tests cross-platform path handling and filesystem iteration.
"""

from pathlib import Path

def count_suffix(directory, suffix):
    suffix = suffix.casefold()
    return sum(path.is_file() and path.suffix.casefold() == suffix
               for path in Path(directory).iterdir())
