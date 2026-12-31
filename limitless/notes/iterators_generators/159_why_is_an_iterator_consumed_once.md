# Question 159: Why is an iterator consumed once?

**Level:** Advanced
**Topic:** Comprehensions, Iterators, and Generators

## Explanation

An iterable produces an iterator; generators yield values lazily. Comprehensions are concise transformations, while generators avoid materializing large sequences.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/iterators_generators/159_why_is_an_iterator_consumed_once.py) contains this runnable example:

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
