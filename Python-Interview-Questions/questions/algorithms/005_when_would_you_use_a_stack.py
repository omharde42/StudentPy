"""Question: When would you use a stack?

Solution: A stack is a last-in, first-out collection. It is useful for
nested structures, undo history, depth-first search, and bracket matching.

```python
def brackets_match(text):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for character in text:
        if character in "([{":
            stack.append(character)
        elif character in pairs:
            if not stack or stack.pop() != pairs[character]:
                return False
    return not stack
```

Explanation: Every closing bracket must match the most recent unmatched
opening bracket. Time and space are `O(n)`.

Why useful: Stacks appear in parsing, interpreters, navigation, and
many common coding problems.
"""
def brackets_match(text):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for character in text:
        if character in "([{":
            stack.append(character)
        elif character in pairs:
            if not stack or stack.pop() != pairs[character]:
                return False
    return not stack
