# Question 116: How do you invert a mapping with repeated values?

**Level:** Advanced
**Topic:** Dictionaries and Sets

## Explanation

Dictionaries map unique hashable keys to values. Sets store unique hashable values and support mathematical operations. Use get(), Counter, and defaultdict for common lookup and counting patterns.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/dictionaries_and_sets/116_how_do_you_invert_a_mapping_with_repeated_values.py) contains this runnable example:

```python
from collections import Counter
print(Counter("banana"))
```

**Output:**

```text
Counter({'a': 3, 'n': 2, 'b': 1})
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
