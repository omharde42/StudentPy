# Question 231: How do you read and write JSON?

**Level:** Important
**Topic:** Files and Data Formats

## Explanation

Use pathlib for paths and open text files with an explicit encoding. Context managers close resources reliably; use standard JSON and CSV libraries, and never load untrusted pickle data.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/files_and_formats/231_how_do_you_read_and_write_json.py) contains this runnable example:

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
