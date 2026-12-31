# Question 060: How do you build text from many pieces?

**Level:** Advanced
**Topic:** Strings and Text Processing

## Explanation

Strings are immutable Unicode sequences. Indexing and methods produce values; strip(), split(), join(), casefold(), f-strings, and explicit encoding solve common text tasks.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/strings_and_text/060_how_do_you_build_text_from_many_pieces.py) contains this runnable example:

```python
print("Straße".casefold() == "STRASSE".casefold())
```

**Output:**

```text
True
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
