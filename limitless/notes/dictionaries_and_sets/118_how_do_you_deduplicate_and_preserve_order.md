# Question 118: How do you deduplicate and preserve order?

**Level:** Advanced
**Topic:** Dictionaries and Sets

## Explanation

Dictionaries map unique hashable keys to values. Sets store unique hashable values and support mathematical operations. Use get(), Counter, and defaultdict for common lookup and counting patterns.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/dictionaries_and_sets/118_how_do_you_deduplicate_and_preserve_order.py) contains this runnable example:

```python
scores = {"Ada": 90}
scores["Lin"] = 95
print(list(scores.items()))
```

**Output:**

```text
[('Ada', 90), ('Lin', 95)]
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
