# Question 283: When is a dictionary better than a list?

**Level:** Standard
**Topic:** Algorithms and Data Structures

## Explanation

Choose structures by operation costs and required semantics. Dictionaries and sets offer average constant-time membership; sorting often costs O(n log n); binary search requires sorted input.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/algorithms_and_structures/283_when_is_a_dictionary_better_than_a_list.py) contains this runnable example:

```python
from collections import deque
q = deque(["first", "second"])
print(q.popleft())
```

**Output:**

```text
first
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
