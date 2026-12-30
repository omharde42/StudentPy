"""Question: When are threads and processes useful?

Solution: Threads are often useful for I/O-bound work; processes can
execute CPU-bound Python work in parallel across cores.

Explanation: Threads share memory, so coordination and race conditions
need attention. Processes have separate memory and additional communication
cost. Measure the actual workload before choosing.

Why useful: This tests practical concurrency knowledge and awareness of
the GIL and coordination costs.
"""
