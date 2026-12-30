"""Question: How can Python read a CSV file when the delimiter may be a comma or a semicolon?

Solution: The example below shows one safe, practical approach.

Explanation: Read a small sample, ask `csv.Sniffer` to estimate the dialect, then create a DictReader with that dialect. For important imports, allow an explicit delimiter because automatic detection can be uncertain on very small or unusual samples.

Why useful: Real exports come from many tools and may use different delimiters or quoting rules.
"""

import csv
from io import StringIO

def read_csv_text(text):
    sample = text[:1024]
    dialect = csv.Sniffer().sniff(sample, delimiters=",;")
    return list(csv.DictReader(StringIO(text), dialect=dialect))

print(read_csv_text("name;score\nAri;90\n"))
