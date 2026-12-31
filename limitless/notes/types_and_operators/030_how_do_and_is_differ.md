# Question 030: How do == and is differ?

**Level:** Important
**Topic:** Types, Values, and Operators

## Explanation

Python values have types such as int, float, str, bool, list, and NoneType. Operators combine and compare them; explicit conversion and numeric precision matter.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/types_and_operators/030_how_do_and_is_differ.py) contains this runnable example:

```python
print(bool([]), bool("python"), None is None)
```

**Output:**

```text
False True True
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
