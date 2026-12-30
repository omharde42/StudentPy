"""Question: How can Python put an exact monetary amount into JSON without silently rounding it?

Solution: The example below shows one safe, practical approach.

Explanation: The standard JSON encoder does not support `Decimal` directly. One safe contract is to serialize money as a string, keeping the decimal digits exact, and document that JavaScript should treat it as a decimal string rather than a binary floating-point number.

Why useful: Money calculations need predictable precision. The data format should not silently change a precise amount into an approximate float.
"""

import json
from decimal import Decimal

def encode_invoice(amount):
    payload = {"amount": str(Decimal(amount)), "currency": "USD"}
    return json.dumps(payload)

print(encode_invoice("19.99"))
