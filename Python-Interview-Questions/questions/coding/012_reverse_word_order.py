"""Question: Reverse the order of words in a sentence.

Solution: See the implementation below.
Explanation: Split on whitespace and join the tokens in reverse order; repeated whitespace is normalized.
Why useful: It tests string tokenization and understanding of what “reverse” means for a sentence.
"""

def reverse_words(sentence):
    return " ".join(sentence.split()[::-1])

print(reverse_words("learn Python one step"))
