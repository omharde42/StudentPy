"""Question 251: What is the standard library?

Level: Important
Topic: Modules, Packages, and the Standard Library
Matching explanation: limitless/notes/modules_and_stdlib/251_what_is_the_standard_library.md

Run this example and explain its output.
"""

import argparse
p = argparse.ArgumentParser()
p.add_argument("--count", type=int, default=1)
print(p.parse_args(["--count", "3"]).count)
