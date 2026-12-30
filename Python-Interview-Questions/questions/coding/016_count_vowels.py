"""Question: Count vowels in a string without counting uppercase and lowercase separately.

Solution: See the implementation below.
Explanation: Case-fold the text and count characters in the vowel set.
Why useful: It is a compact exercise in normalization and generator expressions.
"""

def count_vowels(text):
    vowels = set("aeiou")
    return sum(character in vowels for character in text.casefold())

print(count_vowels("Interview Practice"))
