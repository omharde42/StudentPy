# Question 239: How do you create temporary files?

**Level:** Advanced
**Topic:** Files and Data Formats

## Explanation

Use pathlib for paths and open text files with an explicit encoding. Context managers close resources reliably; use standard JSON and CSV libraries, and never load untrusted pickle data.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/files_and_formats/239_how_do_you_create_temporary_files.py) contains this runnable example:

```python
import csv, io
s = io.StringIO()
csv.writer(s).writerow(["Ada", 10])
print(s.getvalue().strip())
```

**Output:**

```text
Ada,10
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
