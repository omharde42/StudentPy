# Question 237: How do you inspect file metadata?

**Level:** Advanced
**Topic:** Files and Data Formats

## Explanation

Use pathlib for paths and open text files with an explicit encoding. Context managers close resources reliably; use standard JSON and CSV libraries, and never load untrusted pickle data.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/files_and_formats/237_how_do_you_inspect_file_metadata.py) contains this runnable example:

```python
from pathlib import Path
p = Path("example.txt")
print(p.suffix, p.name)
```

**Output:**

```text
.txt example.txt
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
