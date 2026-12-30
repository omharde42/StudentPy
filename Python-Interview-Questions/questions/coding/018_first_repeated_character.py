"""Question: Return the first character encountered for a second time.

Solution: See the implementation below.
Explanation: Scan from left to right with a set and return as soon as a seen character appears again.
Why useful: It tests early exits and expected constant-time membership checks.
"""

def first_repeated(text):
    seen = set()
    for character in text:
        if character in seen:
            return character
        seen.add(character)
    return None

print(first_repeated("interview"))
