# Question 282: How do O(1), O(n), and O(n squared) differ?

**Level:** Standard
**Topic:** Algorithms and Data Structures

## Explanation

Choose structures by operation costs and required semantics. Dictionaries and sets offer average constant-time membership; sorting often costs O(n log n); binary search requires sorted input.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/algorithms_and_structures/282_how_do_o_1_o_n_and_o_n_squared_differ.py) contains this runnable example:

```python
stack = []
stack.extend(["first", "second"])
print(stack.pop())
```

**Output:**

```text
second
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
