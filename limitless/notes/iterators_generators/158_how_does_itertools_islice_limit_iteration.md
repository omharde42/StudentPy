# Question 158: How does itertools.islice() limit iteration?

**Level:** Advanced
**Topic:** Comprehensions, Iterators, and Generators

## Explanation

An iterable produces an iterator; generators yield values lazily. Comprehensions are concise transformations, while generators avoid materializing large sequences.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/iterators_generators/158_how_does_itertools_islice_limit_iteration.py) contains this runnable example:

```python
def countdown(n):
    while n:
        yield n
        n -= 1
print(list(countdown(3)))
```

**Output:**

```text
[3, 2, 1]
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
