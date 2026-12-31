"""Question 220: How do you avoid hiding bugs?

Level: Advanced
Topic: Exceptions and Context Managers
Matching explanation: limitless/notes/exceptions_and_context/220_how_do_you_avoid_hiding_bugs.md

Run this example and explain its output.
"""

from contextlib import contextmanager
@contextmanager
def managed():
    print("open")
    try: yield "resource"
    finally: print("close")
with managed() as item: print(item)
