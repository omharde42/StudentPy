# Question 054: How do you escape special characters?

**Level:** Important
**Topic:** Strings and Text Processing

## Explanation

Strings are immutable Unicode sequences. Indexing and methods produce values; strip(), split(), join(), casefold(), f-strings, and explicit encoding solve common text tasks.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/strings_and_text/054_how_do_you_escape_special_characters.py) contains this runnable example:

```python
print("  hello  ".strip().upper())
```

**Output:**

```text
HELLO
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
