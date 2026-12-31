# Question 052: How do upper(), lower(), and casefold() differ?

**Level:** Important
**Topic:** Strings and Text Processing

## Explanation

Strings are immutable Unicode sequences. Indexing and methods produce values; strip(), split(), join(), casefold(), f-strings, and explicit encoding solve common text tasks.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/strings_and_text/052_how_do_upper_lower_and_casefold_differ.py) contains this runnable example:

```python
print("Straße".casefold() == "STRASSE".casefold())
```

**Output:**

```text
True
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
