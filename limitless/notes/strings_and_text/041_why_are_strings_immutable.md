# Question 041: Why are strings immutable?

**Level:** Standard
**Topic:** Strings and Text Processing

## Explanation

Strings are immutable Unicode sequences. Indexing and methods produce values; strip(), split(), join(), casefold(), f-strings, and explicit encoding solve common text tasks.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/strings_and_text/041_why_are_strings_immutable.py) contains this runnable example:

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
