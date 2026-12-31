# Question 224: How do read(), readline(), and iteration differ?

**Level:** Standard
**Topic:** Files and Data Formats

## Explanation

Use pathlib for paths and open text files with an explicit encoding. Context managers close resources reliably; use standard JSON and CSV libraries, and never load untrusted pickle data.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/files_and_formats/224_how_do_read_readline_and_iteration_differ.py) contains this runnable example:

```python
from pathlib import Path
print(Path("a") / "b.txt")
```

**Output:**

```text
a/b.txt
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
