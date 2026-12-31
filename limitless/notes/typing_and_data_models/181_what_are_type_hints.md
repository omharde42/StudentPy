# Question 181: What are type hints?

**Level:** Standard
**Topic:** Type Hints and Data Models

## Explanation

Type hints communicate intent to readers and static analysis tools; Python generally does not enforce them at runtime. Use built-in generics, unions, TypedDict, Enum, Protocol, and dataclasses to document contracts.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/typing_and_data_models/181_what_are_type_hints.py) contains this runnable example:

```python
def total(values: list[int]) -> int:
    return sum(values)
print(total([2, 4]))
```

**Output:**

```text
6
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
