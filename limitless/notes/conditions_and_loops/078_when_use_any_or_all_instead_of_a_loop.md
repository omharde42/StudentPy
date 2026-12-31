# Question 078: When use any() or all() instead of a loop?

**Level:** Advanced
**Topic:** Conditions and Loops

## Explanation

Conditional statements choose a branch; for loops iterate over items and while loops repeat under a condition. enumerate(), zip(), any(), and all() express common iteration patterns clearly.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/conditions_and_loops/078_when_use_any_or_all_instead_of_a_loop.py) contains this runnable example:

```python
for number in range(1, 4):
    print(number, end=" ")
```

**Output:**

```text
1 2 3
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
