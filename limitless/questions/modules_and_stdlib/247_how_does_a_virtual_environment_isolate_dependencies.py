"""Question 247: How does a virtual environment isolate dependencies?

Level: Standard
Topic: Modules, Packages, and the Standard Library
Matching explanation: limitless/notes/modules_and_stdlib/247_how_does_a_virtual_environment_isolate_dependencies.md

Run this example and explain its output.
"""

import argparse
p = argparse.ArgumentParser()
p.add_argument("--count", type=int, default=1)
print(p.parse_args(["--count", "3"]).count)
