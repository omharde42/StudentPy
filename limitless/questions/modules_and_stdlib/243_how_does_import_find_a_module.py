"""Question 243: How does import find a module?

Level: Standard
Topic: Modules, Packages, and the Standard Library
Matching explanation: limitless/notes/modules_and_stdlib/243_how_does_import_find_a_module.md

Run this example and explain its output.
"""

import argparse
p = argparse.ArgumentParser()
p.add_argument("--count", type=int, default=1)
print(p.parse_args(["--count", "3"]).count)
