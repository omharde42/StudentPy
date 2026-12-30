"""Question: How can a Python command-line tool accept a required input path and a bounded retry count?

Solution: The example below shows one safe, practical approach.

Explanation: Use `argparse` to define and validate options at the command boundary. This produces a useful help page and clear errors before the program starts its main work.

Why useful: Command-line programs are easier to reuse in scripts when their inputs and validation are explicit.
"""

import argparse

def build_parser():
    parser = argparse.ArgumentParser(description="Process an input file")
    parser.add_argument("input_path", help="path to the source file")
    parser.add_argument("--retries", type=int, choices=range(1, 6), default=3)
    return parser

if __name__ == "__main__":
    arguments = build_parser().parse_args()
    print(arguments.input_path, arguments.retries)
