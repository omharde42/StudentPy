"""Question: Serialize a Python dictionary to JSON text and parse it back.

Solution: See the implementation below.
Explanation: Use `json.dumps` for encoding and `json.loads` for decoding; JSON supports a limited set of data types.
Why useful: It tests common API and configuration data exchange.
"""

import json

def json_round_trip(data):
    return json.loads(json.dumps(data))

print(json_round_trip({"name": "Lee", "active": True}))
