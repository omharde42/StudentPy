"""Question: How can Python send an API error that JavaScript can show consistently?

Solution: The example below shows one safe, practical approach.

Explanation: Return a stable JSON shape containing a machine-readable error code and a clear message. Keep the HTTP status separate from the JSON body so JavaScript can check both.

Why useful: A consistent error contract makes frontend error handling simpler and allows messages to change without changing program logic.
"""

import json

def error_response(code, message, status):
    if not 400 <= status <= 599:
        raise ValueError("error status must be between 400 and 599")
    body = json.dumps({"error": {"code": code, "message": message}})
    return status, {"Content-Type": "application/json; charset=utf-8"}, body

print(error_response("not_found", "Item was not found", 404))
