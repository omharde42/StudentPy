"""Question: Create a context manager that reports when a managed block starts and ends.

Solution: See the implementation below.
Explanation: Implement `__enter__` and `__exit__`; returning false from `__exit__` allows exceptions to propagate.
Why useful: It tests resource-management protocols used by files, locks, and transactions.
"""

class ManagedMessage:
    def __enter__(self):
        print("start")
        return self

    def __exit__(self, exception_type, exception, traceback):
        print("end")
        return False

with ManagedMessage():
    print("working")
