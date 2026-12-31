"""Question 212: Why is bare except dangerous?

Level: Important
Topic: Exceptions and Context Managers
Matching explanation: limitless/notes/exceptions_and_context/212_why_is_bare_except_dangerous.md

Run this example and explain its output.
"""

from contextlib import contextmanager
@contextmanager
def managed():
    print("open")
    try: yield "resource"
    finally: print("close")
with managed() as item: print(item)
