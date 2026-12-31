# Question 147: How do you filter in a comprehension?

**Level:** Standard
**Topic:** Comprehensions, Iterators, and Generators

## Explanation

An iterable produces an iterator; generators yield values lazily. Comprehensions are concise transformations, while generators avoid materializing large sequences.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/iterators_generators/147_how_do_you_filter_in_a_comprehension.py) contains this runnable example:

```python
values = iter(["a", "b"])
print(next(values), next(values))
```

**Output:**

```text
a b
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
