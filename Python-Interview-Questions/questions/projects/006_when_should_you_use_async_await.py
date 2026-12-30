"""Question: When should you use `async`/`await`?

Solution: Use asynchronous functions for workloads with many concurrent
I/O waits when the libraries involved support asynchronous operations.

```python
import asyncio

async def main():
    await asyncio.sleep(0.1)
    return "done"

print(asyncio.run(main()))
```

Explanation: `await` gives the event loop a chance to run other tasks
while one task waits. It does not automatically make CPU-bound work faster;
blocking calls inside an async function can stall the event loop.

Why useful: It helps serve many network connections efficiently when
using an async-capable framework or client.
"""
import asyncio

async def main():
    await asyncio.sleep(0.1)
    return "done"

print(asyncio.run(main()))
