"""Question 204: How do else and finally behave?

Level: Standard
Topic: Exceptions and Context Managers
Matching explanation: limitless/notes/exceptions_and_context/204_how_do_else_and_finally_behave.md

Run this example and explain its output.
"""

from contextlib import contextmanager
@contextmanager
def managed():
    print("open")
    try: yield "resource"
    finally: print("close")
with managed() as item: print(item)
