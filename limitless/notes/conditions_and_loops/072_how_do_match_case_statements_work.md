# Question 072: How do match/case statements work?

**Level:** Important
**Topic:** Conditions and Loops

## Explanation

Conditional statements choose a branch; for loops iterate over items and while loops repeat under a condition. enumerate(), zip(), any(), and all() express common iteration patterns clearly.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/conditions_and_loops/072_how_do_match_case_statements_work.py) contains this runnable example:

```python
print(any(value < 0 for value in [2, -1, 4]))
```

**Output:**

```text
True
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
