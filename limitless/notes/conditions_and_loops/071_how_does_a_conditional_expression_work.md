# Question 071: How does a conditional expression work?

**Level:** Important
**Topic:** Conditions and Loops

## Explanation

Conditional statements choose a branch; for loops iterate over items and while loops repeat under a condition. enumerate(), zip(), any(), and all() express common iteration patterns clearly.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/conditions_and_loops/071_how_does_a_conditional_expression_work.py) contains this runnable example:

```python
for i, fruit in enumerate(["pear", "plum"], start=1):
    print(i, fruit)
```

**Output:**

```text
1 pear
2 plum
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
