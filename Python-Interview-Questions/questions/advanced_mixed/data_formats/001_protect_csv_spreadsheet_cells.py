"""Question: A Python export writes user-provided text to CSV that people open in spreadsheet software. How can it reduce formula execution risk?

Solution: The example below shows one safe, practical approach.

Explanation: Before writing a cell, detect text beginning with spreadsheet formula markers such as `=`, `+`, `-`, or `@`, and prefix it with a text marker such as an apostrophe according to the target spreadsheet’s behavior. Then use `csv.writer`; do not build CSV rows by joining strings.

Why useful: CSV quoting protects the file structure, but it does not stop spreadsheet software from treating a cell as a formula.
"""

import csv
from io import StringIO

def safe_spreadsheet_text(value):
    text = str(value)
    if text.startswith(("=", "+", "-", "@")):
        return "'" + text
    return text

def export_rows(rows):
    output = StringIO()
    writer = csv.writer(output)
    writer.writerows([[safe_spreadsheet_text(value) for value in row] for row in rows])
    return output.getvalue()

print(export_rows([["Name", "Note"], ["Ari", "=1+1"]]))
