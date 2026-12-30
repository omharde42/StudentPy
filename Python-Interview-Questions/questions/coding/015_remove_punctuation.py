"""Question: Remove punctuation from text while preserving letters, digits, and spaces.

Solution: See the implementation below.
Explanation: Use Unicode-aware character checks to retain alphanumeric characters and whitespace.
Why useful: It tests string methods and makes the input-cleaning rule explicit.
"""

def remove_punctuation(text):
    return "".join(char for char in text if char.isalnum() or char.isspace())

print(remove_punctuation("Hi, Python! 2026."))
