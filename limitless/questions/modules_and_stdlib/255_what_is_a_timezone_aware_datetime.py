"""Question 255: What is a timezone-aware datetime?

Level: Important
Topic: Modules, Packages, and the Standard Library
Matching explanation: limitless/notes/modules_and_stdlib/255_what_is_a_timezone_aware_datetime.md

Run this example and explain its output.
"""

import argparse
p = argparse.ArgumentParser()
p.add_argument("--count", type=int, default=1)
print(p.parse_args(["--count", "3"]).count)
