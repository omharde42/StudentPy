"""Question 208: What is a context manager?

Level: Standard
Topic: Exceptions and Context Managers
Matching explanation: limitless/notes/exceptions_and_context/208_what_is_a_context_manager.md

Run this example and explain its output.
"""

from contextlib import contextmanager
@contextmanager
def managed():
    print("open")
    try: yield "resource"
    finally: print("close")
with managed() as item: print(item)
