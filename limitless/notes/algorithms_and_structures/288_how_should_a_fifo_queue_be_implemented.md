# Question 288: How should a FIFO queue be implemented?

**Level:** Standard
**Topic:** Algorithms and Data Structures

## Explanation

Choose structures by operation costs and required semantics. Dictionaries and sets offer average constant-time membership; sorting often costs O(n log n); binary search requires sorted input.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/algorithms_and_structures/288_how_should_a_fifo_queue_be_implemented.py) contains this runnable example:

```python
def has_duplicate(values): return len(values) != len(set(values))
print(has_duplicate([1, 2, 1]))
```

**Output:**

```text
True
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
