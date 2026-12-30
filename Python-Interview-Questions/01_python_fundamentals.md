# Python Fundamentals — 10 Questions

## 1. What is the difference between a list and a tuple?

**Solution:** Both are ordered collections. A list is mutable, so its contents
can be changed; a tuple is immutable, so its structure cannot be changed after
creation.

```python
colors = ["red", "blue"]
colors.append("green")
point = (4, 7)
```

**Explanation:** Use a list for a collection that changes. Use a tuple for a
fixed group of values, such as coordinates. A tuple can be used as a
dictionary key when all of its items are hashable.

**Why useful:** Choosing the right collection communicates intent and avoids
accidental changes to fixed data.

## 2. What is the difference between `==` and `is`?

**Solution:** `==` compares values; `is` checks whether two references point
to the same object.

```python
first = [1, 2]
second = [1, 2]
print(first == second)  # True: same contents
print(first is second)  # False: separate objects
```

**Explanation:** Use `is` for identity checks, especially `value is None`.
Use `==` for ordinary value comparisons.

**Why useful:** Confusing value equality with object identity can lead to
subtle conditional and caching bugs.

## 3. What are mutable and immutable objects?

**Solution:** A mutable object can change in place (for example, `list` or
`dict`); an immutable object cannot (for example, `int`, `str`, or `tuple`).
Rebinding a variable is different from changing the object it refers to.

**Explanation:** If two variables refer to the same mutable object, changing
it through one variable is visible through the other. Immutable values avoid
that kind of shared in-place change.

**Why useful:** This distinction is essential for understanding function
arguments, shared state, dictionary keys, and default arguments.

## 4. What is the mutable default argument pitfall?

**Solution:** Default values are evaluated once when the function is defined,
so a mutable default is shared between calls. Use `None` and create a fresh
object inside the function.

```python
def add_item(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items
```

**Explanation:** The list is created for each call that does not supply
`items`, instead of being retained as function state.

**Why useful:** This is a frequent Python interview question and a common
source of unexpected state leaking between requests.

## 5. What is the difference between an iterable and an iterator?

**Solution:** An iterable can provide an iterator, usually through
`iter(value)`. An iterator produces values one at a time through `next()` and
remembers its current position.

```python
numbers = [1, 2, 3]       # iterable
iterator = iter(numbers)  # iterator
print(next(iterator))    # 1
```

**Explanation:** A `for` loop obtains an iterator from an iterable and keeps
requesting values until it is exhausted.

**Why useful:** Understanding the protocol helps when working with generators,
large files, database results, and lazy pipelines.

## 6. What is a generator, and when would you use one?

**Solution:** A generator is an iterator that yields values on demand. A
generator function uses `yield`.

```python
def squares(limit):
    for number in range(limit):
        yield number * number
```

**Explanation:** Unlike building a full list, this retains only the current
state and the next value. The generator is consumed as it is iterated.

**Why useful:** Generators can process large data streams with low memory use
and make pipelines easier to compose.

## 7. What do `*args` and `**kwargs` do?

**Solution:** `*args` collects extra positional arguments into a tuple;
`**kwargs` collects extra keyword arguments into a dictionary.

```python
def describe(name, *tags, **details):
    return name, tags, details

print(describe("Sam", "student", level=2))
```

**Explanation:** They are also used to unpack a tuple/list or dictionary when
calling another function: `function(*values, **options)`.

**Why useful:** They help build flexible wrappers and pass options through
layers of an application. Prefer explicit parameters when the interface is
known.

## 8. What is a decorator?

**Solution:** A decorator is a callable that takes a function (or class) and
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

**Explanation:** The `@announce` syntax is shorthand for
`function = announce(function)`. `wraps` preserves useful metadata such as
the wrapped function's name.

**Why useful:** Decorators are common in logging, authorization, caching,
framework routes, and timing.

## 9. How should exceptions be handled?

**Solution:** Catch the specific error you can handle, and let unexpected
errors remain visible. Use `finally` for cleanup, or a context manager for
resources.

```python
try:
    age = int("21")
except ValueError as error:
    print(f"Age must be a whole number: {error}")
```

**Explanation:** Catching `Exception` broadly or silently ignoring errors can
hide defects. Raise a meaningful exception when the current function cannot
recover.

**Why useful:** Reliable error handling makes programs safer to operate and
easier to debug.

## 10. What is the Global Interpreter Lock (GIL)?

**Solution:** In the standard CPython build, the GIL allows only one thread at
a time to execute Python bytecode within a process.

**Explanation:** Threads are still useful for I/O-bound work because they can
wait on network or file operations while another thread runs. For CPU-bound
parallel work, processes can run in separate interpreters; native libraries
may also release the GIL.

**Why useful:** This informs the choice between threads, processes, and
asynchronous I/O when optimizing a real workload.
