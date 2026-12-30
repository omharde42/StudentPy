"""Question: What do `*args` and `**kwargs` do?

Solution: `*args` collects extra positional arguments into a tuple;
`**kwargs` collects extra keyword arguments into a dictionary.

```python
def describe(name, *tags, **details):
    return name, tags, details

print(describe("Sam", "student", level=2))
```

Explanation: They are also used to unpack a tuple/list or dictionary when
calling another function: `function(*values, **options)`.

Why useful: They help build flexible wrappers and pass options through
layers of an application. Prefer explicit parameters when the interface is
known.
"""
def describe(name, *tags, **details):
    return name, tags, details

print(describe("Sam", "student", level=2))
