"""Question: How can a Python API tell JavaScript that a cached response has not changed?

Solution: The example below shows one safe, practical approach.

Explanation: Compute a stable tag for the response data and compare it with the request’s `If-None-Match` value. Return status 304 with no body when the tags match, otherwise return the body and its ETag.

Why useful: Conditional requests can reduce repeated downloads for data that changes infrequently.
"""

import hashlib
import json

def conditional_json(data, if_none_match=None):
    body = json.dumps(data, sort_keys=True, separators=(",", ":"))
    etag = '"' + hashlib.sha256(body.encode("utf-8")).hexdigest() + '"'
    if if_none_match == etag:
        return 304, {"ETag": etag}, ""
    return 200, {"Content-Type": "application/json", "ETag": etag}, body

print(conditional_json({"ready": True})[0])
