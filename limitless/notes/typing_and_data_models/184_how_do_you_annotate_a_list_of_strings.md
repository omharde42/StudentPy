# Question 184: How do you annotate a list of strings?

**Level:** Standard
**Topic:** Type Hints and Data Models

## Explanation

Type hints communicate intent to readers and static analysis tools; Python generally does not enforce them at runtime. Use built-in generics, unions, TypedDict, Enum, Protocol, and dataclasses to document contracts.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/typing_and_data_models/184_how_do_you_annotate_a_list_of_strings.py) contains this runnable example:

```python
from dataclasses import dataclass, field
@dataclass
class Cart:
    items: list[str] = field(default_factory=list)
print(Cart())
```

**Output:**

```text
Cart(items=[])
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
