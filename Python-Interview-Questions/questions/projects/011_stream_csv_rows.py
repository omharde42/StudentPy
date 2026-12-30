"""Question: Read CSV rows one at a time without loading the entire file.

Solution: See the implementation below.
Explanation: Use `csv.DictReader` as an iterator inside a context manager and yield each row.
Why useful: It tests streaming, file safety, and practical data ingestion.
"""

import csv

def rows_from_csv(path):
    with open(path, newline="", encoding="utf-8") as file:
        yield from csv.DictReader(file)
