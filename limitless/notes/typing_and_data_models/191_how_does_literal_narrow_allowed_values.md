# Question 191: How does Literal narrow allowed values?

**Level:** Important
**Topic:** Type Hints and Data Models

## Explanation

Type hints communicate intent to readers and static analysis tools; Python generally does not enforce them at runtime. Use built-in generics, unions, TypedDict, Enum, Protocol, and dataclasses to document contracts.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/typing_and_data_models/191_how_does_literal_narrow_allowed_values.py) contains this runnable example:

```python
from enum import Enum
class Color(Enum): RED = "red"
print(Color.RED.value)
```

**Output:**

```text
red
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
