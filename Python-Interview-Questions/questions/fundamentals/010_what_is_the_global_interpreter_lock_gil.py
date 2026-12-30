"""Question: What is the Global Interpreter Lock (GIL)?

Solution: In the standard CPython build, the GIL allows only one thread at
a time to execute Python bytecode within a process.

Explanation: Threads are still useful for I/O-bound work because they can
wait on network or file operations while another thread runs. For CPU-bound
parallel work, processes can run in separate interpreters; native libraries
may also release the GIL.

Why useful: This informs the choice between threads, processes, and
asynchronous I/O when optimizing a real workload.
"""
