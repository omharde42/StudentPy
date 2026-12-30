"""Question: Run independent asynchronous tasks concurrently and collect their results.

Solution: See the implementation below.
Explanation: Create tasks in one event loop and await them together with `asyncio.gather`.
Why useful: It tests cooperative concurrency and when async can help I/O-bound tasks.
"""

import asyncio

async def get_value(value):
    await asyncio.sleep(0)
    return value

async def collect_values():
    return await asyncio.gather(get_value(1), get_value(2))

if __name__ == "__main__":
    print(asyncio.run(collect_values()))
