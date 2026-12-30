"""Question: Read a large text file and count its lines

Solution:

```python
def count_lines(path):
    with open(path, encoding="utf-8") as file:
        return sum(1 for _ in file)
```

Explanation: Iterating over a file reads it line by line instead of
loading all contents into memory. The context manager closes the file even
if an error occurs. Runtime is `O(n)` in file size and extra memory is `O(1)`
apart from the current line.

Why useful: This demonstrates safe resource handling and memory-aware
processing for files larger than available RAM.
"""
def count_lines(path):
    with open(path, encoding="utf-8") as file:
        return sum(1 for _ in file)
