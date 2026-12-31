# Question 097: How do you create a 2D list safely?

**Level:** Advanced
**Topic:** Lists, Tuples, and Sequences

## Explanation

Lists are mutable ordered sequences; tuples are immutable. Understand aliasing and shallow copies, and select append(), extend(), slicing, sorting, or deque according to the operation.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/lists_tuples_sequences/097_how_do_you_create_a_2d_list_safely.py) contains this runnable example:

```python
values = [1, 2]
values.append(3)
values.extend([4, 5])
print(values)
```

**Output:**

```text
[1, 2, 3, 4, 5]
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
