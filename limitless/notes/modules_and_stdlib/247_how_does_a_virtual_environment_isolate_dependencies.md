# Question 247: How does a virtual environment isolate dependencies?

**Level:** Standard
**Topic:** Modules, Packages, and the Standard Library

## Explanation

Modules package reusable code; packages organize modules. Keep imports explicit, avoid expensive import-time work, use virtual environments for dependencies, and learn the standard library before adding packages.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/modules_and_stdlib/247_how_does_a_virtual_environment_isolate_dependencies.py) contains this runnable example:

```python
import argparse
p = argparse.ArgumentParser()
p.add_argument("--count", type=int, default=1)
print(p.parse_args(["--count", "3"]).count)
```

**Output:**

```text
3
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
