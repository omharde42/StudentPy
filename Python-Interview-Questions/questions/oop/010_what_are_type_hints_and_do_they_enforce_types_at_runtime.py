"""Question: What are type hints, and do they enforce types at runtime?

Solution: Type hints document the expected types of parameters,
attributes, and return values. Python does not normally enforce them at
runtime.

```python
def greet(name: str) -> str:
    return f"Hello, {name}"
```

Explanation: Editors and static-analysis tools can use annotations to
find mistakes before execution. Runtime validation requires explicit code
or a validation library.

Why useful: Type hints improve readability, editor support, and
maintainability in larger codebases.
"""
def greet(name: str) -> str:
    return f"Hello, {name}"
