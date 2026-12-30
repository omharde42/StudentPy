"""Question: How do you process CSV data in Python?

Solution: Use the standard-library `csv` module and open text files with
`newline=""`.

```python
import csv

def read_students(path):
    with open(path, newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))
```

Explanation: `DictReader` maps column names to values, which are strings
by default. Convert and validate fields such as marks or ages before using
them. For very large files, iterate over the reader instead of returning a
list.

Why useful: CSV is a widely used interchange format, and the example
demonstrates resource safety, parsing, and validation.
"""
import csv

def read_students(path):
    with open(path, newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))
