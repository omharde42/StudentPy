"""Question 259: How do you create a package entry point?

Level: Advanced
Topic: Modules, Packages, and the Standard Library
Matching explanation: limitless/notes/modules_and_stdlib/259_how_do_you_create_a_package_entry_point.md

Run this example and explain its output.
"""

import argparse
p = argparse.ArgumentParser()
p.add_argument("--count", type=int, default=1)
print(p.parse_args(["--count", "3"]).count)
