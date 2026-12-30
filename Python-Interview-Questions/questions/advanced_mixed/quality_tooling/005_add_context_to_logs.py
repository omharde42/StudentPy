"""Question: How can Python add a request identifier to every log message handled by one part of an application?

Solution: The example below shows one safe, practical approach.

Explanation: Use a `LoggerAdapter` with contextual fields. The logging format must include the field, and each request should use its own adapter rather than changing shared global logging state.

Why useful: A request ID helps connect related events when many users’ operations appear together in the same log stream.
"""

import logging

logging.basicConfig(level=logging.INFO, format="%(request_id)s %(message)s")
logger = logging.getLogger("service")
request_logger = logging.LoggerAdapter(logger, {"request_id": "req-42"})
request_logger.info("profile loaded")
