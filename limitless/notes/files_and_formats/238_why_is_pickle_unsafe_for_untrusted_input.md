# Question 238: Why is pickle unsafe for untrusted input?

**Level:** Advanced
**Topic:** Files and Data Formats

## Explanation

Use pathlib for paths and open text files with an explicit encoding. Context managers close resources reliably; use standard JSON and CSV libraries, and never load untrusted pickle data.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/files_and_formats/238_why_is_pickle_unsafe_for_untrusted_input.py) contains this runnable example:

```python
import json
print(json.loads(json.dumps({"ok": True}))["ok"])
```

**Output:**

```text
True
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
