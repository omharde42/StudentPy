"""Question: A Python job receives a very large JSON Lines file. How can it read each record without loading the entire file into memory?

Solution: The example below shows one safe, practical approach.

Explanation: Iterate over the file one line at a time and call `json.loads` for each non-empty line. Include the line number in a parse error so a bad record can be found quickly.

Why useful: Streaming keeps memory use small and is useful for logs, exports, and machine-learning datasets.
"""

import json

def read_json_lines(path):
    with open(path, encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            if not line.strip():
                continue
            try:
                yield json.loads(line)
            except json.JSONDecodeError as error:
                raise ValueError(f"invalid JSON on line {line_number}") from error
