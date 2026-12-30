"""Question: What is the difference between logging and `print`?

Solution: `print` writes text directly, usually for simple interactive
output. The `logging` module supports severity levels, timestamps, formatting,
and configurable destinations.

```python
import logging

logging.basicConfig(level=logging.INFO)
logging.info("Import completed")
```

Explanation: Applications can filter or route logs without changing each
call site. Avoid logging passwords, tokens, or other sensitive values.

Why useful: Logs help developers diagnose production issues while
keeping operational output manageable.
"""
import logging

logging.basicConfig(level=logging.INFO)
logging.info("Import completed")
