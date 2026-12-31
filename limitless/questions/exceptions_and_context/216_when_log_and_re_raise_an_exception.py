"""Question 216: When log and re-raise an exception?

Level: Advanced
Topic: Exceptions and Context Managers
Matching explanation: limitless/notes/exceptions_and_context/216_when_log_and_re_raise_an_exception.md

Run this example and explain its output.
"""

from contextlib import contextmanager
@contextmanager
def managed():
    print("open")
    try: yield "resource"
    finally: print("close")
with managed() as item: print(item)
