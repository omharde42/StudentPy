"""Question 271: How do you read a traceback?

Level: Important
Topic: Testing, Debugging, and Code Quality
Matching explanation: limitless/notes/testing_and_quality/271_how_do_you_read_a_traceback.md

Run this example and explain its output.
"""

import logging
logging.basicConfig(level=logging.WARNING)
logging.warning("low disk space")
