"""Question: Run a blocking I/O-style function on several inputs using a thread pool.

Solution: See the implementation below.
Explanation: ThreadPoolExecutor maps work to a bounded pool and returns results in input order.
Why useful: It tests practical I/O concurrency and controlled resource usage.
"""

from concurrent.futures import ThreadPoolExecutor

def normalize_name(name):
    return name.strip().title()

def normalize_names(names):
    with ThreadPoolExecutor(max_workers=4) as executor:
        return list(executor.map(normalize_name, names))

print(normalize_names([" ari", "SAM "]))
