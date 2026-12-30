"""Question: Return the longest word from a sentence, or None when it has no words.

Solution: See the implementation below.
Explanation: Split into words and select the maximum by length, handling empty input explicitly.
Why useful: It tests built-ins, key functions, and empty-input handling.
"""

def longest_word(sentence):
    words = sentence.split()
    return max(words, key=len) if words else None

print(longest_word("Python makes problem solving fun"))
