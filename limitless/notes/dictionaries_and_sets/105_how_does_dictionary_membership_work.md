# Question 105: How does dictionary membership work?

**Level:** Standard
**Topic:** Dictionaries and Sets

## Explanation

Dictionaries map unique hashable keys to values. Sets store unique hashable values and support mathematical operations. Use get(), Counter, and defaultdict for common lookup and counting patterns.

**Key idea:** Explain the behavior named in the question, identify the relevant Python construct, and consider what changes for an empty, missing, or boundary input when applicable.

## Example

The matching [Python file](../../questions/dictionaries_and_sets/105_how_does_dictionary_membership_work.py) contains this runnable example:

```python
person = {"name": "Mina", "age": 14}
print(person.get("city", "unknown"))
```

**Output:**

```text
unknown
```

## Check your understanding

Predict the output before running the file. Then change one input and explain the result.
