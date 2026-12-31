# Question 103: How do you add, update, and remove a key?

**Level:** Standard
**Topic:** Dictionaries and Sets

## Explanation

Dictionaries map unique hashable keys to values. Sets store unique hashable values and support mathematical operations. Use get(), Counter, and defaultdict for common lookup and counting patterns.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/dictionaries_and_sets/103_how_do_you_add_update_and_remove_a_key.py) contains this runnable example:

```python
print({1, 2, 2, 3}, {1, 2} & {2, 3})
```

**Output:**

```text
{1, 2, 3} {2}
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
