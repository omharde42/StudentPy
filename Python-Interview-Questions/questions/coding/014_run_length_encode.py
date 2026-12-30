"""Question: Compress adjacent repeated characters into character-count pairs.

Solution: See the implementation below.
Explanation: Track each run and emit its character and length when the character changes.
Why useful: It tests a one-pass scan and careful handling of the final run.
"""

def run_length_encode(text):
    if not text:
        return ""
    encoded = []
    current, count = text[0], 1
    for character in text[1:]:
        if character == current:
            count += 1
        else:
            encoded.append(f"{current}{count}")
            current, count = character, 1
    encoded.append(f"{current}{count}")
    return "".join(encoded)

print(run_length_encode("aaabbc"))
