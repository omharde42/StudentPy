"""Question 315: Why is pickle unsafe for untrusted data?

Level: Important
Topic: Databases, APIs, Security, and Delivery
Matching explanation: limitless/notes/databases_apis_security/315_why_is_pickle_unsafe_for_untrusted_data.md

Run this example and explain its output.
"""

import html
print(html.escape("<script>"))
