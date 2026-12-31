# Question 033: How does short-circuit evaluation work?

**Level:** Important
**Topic:** Types, Values, and Operators

## Explanation

Python values have types such as int, float, str, bool, list, and NoneType. Operators combine and compare them; explicit conversion and numeric precision matter.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/types_and_operators/033_how_does_short_circuit_evaluation_work.py) contains this runnable example:

```python
print(7 / 2, 7 // 2, 7 % 2)
```

**Output:**

```text
3.5 3 1
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
