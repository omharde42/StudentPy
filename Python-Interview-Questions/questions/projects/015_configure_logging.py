"""Question: Configure a logger and emit an informational message.

Solution: See the implementation below.
Explanation: Use the logging module and severity levels rather than print statements for application diagnostics.
Why useful: It tests production-friendly observability and log-level awareness.
"""

import logging

def run_job():
    logging.basicConfig(level=logging.INFO)
    logging.getLogger(__name__).info("job started")

if __name__ == "__main__":
    run_job()
