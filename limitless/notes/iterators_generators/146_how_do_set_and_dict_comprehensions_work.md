# Question 146: How do set and dict comprehensions work?

**Level:** Standard
**Topic:** Comprehensions, Iterators, and Generators

## Explanation

An iterable produces an iterator; generators yield values lazily. Comprehensions are concise transformations, while generators avoid materializing large sequences.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/iterators_generators/146_how_do_set_and_dict_comprehensions_work.py) contains this runnable example:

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
