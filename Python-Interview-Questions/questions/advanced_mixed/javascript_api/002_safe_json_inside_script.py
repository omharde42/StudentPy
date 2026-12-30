"""Question: Python needs to place JSON data inside an HTML script tag for JavaScript. What extra escaping should it consider?

Solution: The example below shows one safe, practical approach.

Explanation: JSON encoding handles quotes and backslashes, but a `<` in a value can still look like the start of an HTML tag in some contexts. Replace `<`, `>`, and `&` with Unicode escapes before embedding JSON in a script element. Prefer a separate JSON response when possible.

Why useful: This question tests understanding that valid JSON and safe HTML embedding are related but different contexts.
"""

import json

def json_for_script(data):
    encoded = json.dumps(data, ensure_ascii=False)
    return encoded.replace("<", "\u003c").replace(">", "\u003e").replace("&", "\u0026")

print(json_for_script({"message": "<hello>"}))
