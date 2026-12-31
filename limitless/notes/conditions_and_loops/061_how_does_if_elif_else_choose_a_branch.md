# Question 061: How does if/elif/else choose a branch?

**Level:** Standard
**Topic:** Conditions and Loops

## Explanation

Conditional statements choose a branch; for loops iterate over items and while loops repeat under a condition. enumerate(), zip(), any(), and all() express common iteration patterns clearly.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/conditions_and_loops/061_how_does_if_elif_else_choose_a_branch.py) contains this runnable example:

```python
score = 82
grade = "A" if score >= 90 else "B" if score >= 80 else "C"
print(grade)
```

**Output:**

```text
B
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
