# Question 153: How does yield from work?

**Level:** Important
**Topic:** Comprehensions, Iterators, and Generators

## Explanation

An iterable produces an iterator; generators yield values lazily. Comprehensions are concise transformations, while generators avoid materializing large sequences.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/iterators_generators/153_how_does_yield_from_work.py) contains this runnable example:

```python
print([n * n for n in range(5)])
```

**Output:**

```text
[0, 1, 4, 9, 16]
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
