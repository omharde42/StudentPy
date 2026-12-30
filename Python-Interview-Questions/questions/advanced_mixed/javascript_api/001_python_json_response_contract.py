"""Question: A JavaScript page expects a list of products from Python. What response shape should both sides agree on?

Solution: The example below shows one safe, practical approach.

Explanation: Return a documented JSON object with predictable field names and types, for example an `items` array and a numeric `count`. Python can create this shape as a dictionary and serialize it with `json.dumps`; JavaScript can then read those same keys.

Why useful: An explicit response contract lets frontend and backend developers work separately without guessing field names.
"""

import json

def product_response(products):
    payload = {
        "items": [{"id": item[0], "name": item[1]} for item in products],
        "count": len(products),
    }
    return json.dumps(payload)

print(product_response([(1, "Notebook")]))
