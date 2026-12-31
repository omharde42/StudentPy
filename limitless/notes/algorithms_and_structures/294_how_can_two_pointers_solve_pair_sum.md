# Question 294: How can two pointers solve pair sum?

**Level:** Important
**Topic:** Algorithms and Data Structures

## Explanation

Choose structures by operation costs and required semantics. Dictionaries and sets offer average constant-time membership; sorting often costs O(n log n); binary search requires sorted input.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/algorithms_and_structures/294_how_can_two_pointers_solve_pair_sum.py) contains this runnable example:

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
