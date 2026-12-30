"""Question: How should exceptions be handled?

Solution: Catch the specific error you can handle, and let unexpected
errors remain visible. Use `finally` for cleanup, or a context manager for
resources.

```python
try:
    age = int("21")
except ValueError as error:
    print(f"Age must be a whole number: {error}")
```

Explanation: Catching `Exception` broadly or silently ignoring errors can
hide defects. Raise a meaningful exception when the current function cannot
recover.

Why useful: Reliable error handling makes programs safer to operate and
easier to debug.
"""
try:
    age = int("21")
except ValueError as error:
    print(f"Age must be a whole number: {error}")
