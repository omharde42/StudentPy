# Question 098: When is deque better than list?

**Level:** Advanced
**Topic:** Lists, Tuples, and Sequences

## Explanation

Lists are mutable ordered sequences; tuples are immutable. Understand aliasing and shallow copies, and select append(), extend(), slicing, sorting, or deque according to the operation.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/lists_tuples_sequences/098_when_is_deque_better_than_list.py) contains this runnable example:

```python
items = ["b", "a"]
print(sorted(items), items)
```

**Output:**

```text
['a', 'b'] ['b', 'a']
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
