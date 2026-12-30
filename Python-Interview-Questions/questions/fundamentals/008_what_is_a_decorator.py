"""Question: What is a decorator?

Solution: A decorator is a callable that takes a function (or class) and
returns a replacement, often adding behavior around the original.

```python
from functools import wraps

def announce(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        print("Starting")
        return function(*args, **kwargs)
    return wrapper
```

Explanation: The `@announce` syntax is shorthand for
`function = announce(function)`. `wraps` preserves useful metadata such as
the wrapped function's name.

Why useful: Decorators are common in logging, authorization, caching,
framework routes, and timing.
"""
from functools import wraps

def announce(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        print("Starting")
        return function(*args, **kwargs)
    return wrapper
