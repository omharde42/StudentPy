# Question 083: How do append() and extend() differ?

**Level:** Standard
**Topic:** Lists, Tuples, and Sequences

## Explanation

Lists are mutable ordered sequences; tuples are immutable. Understand aliasing and shallow copies, and select append(), extend(), slicing, sorting, or deque according to the operation.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/lists_tuples_sequences/083_how_do_append_and_extend_differ.py) contains this runnable example:

```python
first, *middle, last = [1, 2, 3, 4]
print(first, middle, last)
```

**Output:**

```text
1 [2, 3] 4
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
