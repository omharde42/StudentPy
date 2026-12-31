# Question 182: Do annotations enforce types at runtime?

**Level:** Standard
**Topic:** Type Hints and Data Models

## Explanation

Type hints communicate intent to readers and static analysis tools; Python generally does not enforce them at runtime. Use built-in generics, unions, TypedDict, Enum, Protocol, and dataclasses to document contracts.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/typing_and_data_models/182_do_annotations_enforce_types_at_runtime.py) contains this runnable example:

```python
def label(name: str | None) -> str:
    return name if name is not None else "anonymous"
print(label(None))
```

**Output:**

```text
anonymous
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
