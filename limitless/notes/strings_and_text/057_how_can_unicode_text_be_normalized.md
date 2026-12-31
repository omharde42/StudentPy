# Question 057: How can Unicode text be normalized?

**Level:** Advanced
**Topic:** Strings and Text Processing

## Explanation

Strings are immutable Unicode sequences. Indexing and methods produce values; strip(), split(), join(), casefold(), f-strings, and explicit encoding solve common text tasks.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/strings_and_text/057_how_can_unicode_text_be_normalized.py) contains this runnable example:

```python
text = "python"
print(text[0], text[-1], text[1:4])
```

**Output:**

```text
p n yth
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
