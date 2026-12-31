# Question 082: How do you create empty lists and tuples?

**Level:** Standard
**Topic:** Lists, Tuples, and Sequences

## Explanation

Lists are mutable ordered sequences; tuples are immutable. Understand aliasing and shallow copies, and select append(), extend(), slicing, sorting, or deque according to the operation.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/lists_tuples_sequences/082_how_do_you_create_empty_lists_and_tuples.py) contains this runnable example:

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
