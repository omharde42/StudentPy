"""Question: Check whether two strings are anagrams, ignoring spaces and letter case.

Solution: See the implementation below.
Explanation: Normalize case, remove whitespace, then compare character frequency counts.
Why useful: Anagram tasks test normalization, counting, and equality of multisets.
"""

from collections import Counter

def are_anagrams(left, right):
    normalize = lambda text: "".join(text.casefold().split())
    return Counter(normalize(left)) == Counter(normalize(right))

print(are_anagrams("Dormitory", "Dirty room"))
