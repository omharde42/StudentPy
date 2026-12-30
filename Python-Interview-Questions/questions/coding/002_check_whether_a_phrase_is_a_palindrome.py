"""Question: Check whether a phrase is a palindrome

Solution:

```python
def is_palindrome(text):
    cleaned = "".join(character.casefold() for character in text
                      if character.isalnum())
    return cleaned == cleaned[::-1]

print(is_palindrome("A man, a plan, a canal: Panama"))  # True
```

Explanation: Normalization removes punctuation and ignores case before
comparing the string with its reverse. Time and extra space are `O(n)`.

Why useful: Interviewers often expect you to clarify whether spaces,
punctuation, and letter case should count.
"""
def is_palindrome(text):
    cleaned = "".join(character.casefold() for character in text
                      if character.isalnum())
    return cleaned == cleaned[::-1]

print(is_palindrome("A man, a plan, a canal: Panama"))  # True
