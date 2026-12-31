# Question 145: How do list comprehensions work?

**Level:** Standard
**Topic:** Comprehensions, Iterators, and Generators

## Explanation

An iterable produces an iterator; generators yield values lazily. Comprehensions are concise transformations, while generators avoid materializing large sequences.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/iterators_generators/145_how_do_list_comprehensions_work.py) contains this runnable example:

```python
print([n * n for n in range(5)])
```

**Output:**

```text
[0, 1, 4, 9, 16]
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
