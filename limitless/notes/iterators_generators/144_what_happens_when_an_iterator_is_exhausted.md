# Question 144: What happens when an iterator is exhausted?

**Level:** Standard
**Topic:** Comprehensions, Iterators, and Generators

## Explanation

An iterable produces an iterator; generators yield values lazily. Comprehensions are concise transformations, while generators avoid materializing large sequences.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/iterators_generators/144_what_happens_when_an_iterator_is_exhausted.py) contains this runnable example:

```python
from itertools import chain
print(list(chain([1, 2], [3])))
```

**Output:**

```text
[1, 2, 3]
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
