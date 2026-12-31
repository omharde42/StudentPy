# Question 096: How can nested lists be aliased accidentally?

**Level:** Advanced
**Topic:** Lists, Tuples, and Sequences

## Explanation

Lists are mutable ordered sequences; tuples are immutable. Understand aliasing and shallow copies, and select append(), extend(), slicing, sorting, or deque according to the operation.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/lists_tuples_sequences/096_how_can_nested_lists_be_aliased_accidentally.py) contains this runnable example:

```python
matrix = [[0] * 2 for _ in range(3)]
print(matrix)
```

**Output:**

```text
[[0, 0], [0, 0], [0, 0]]
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
