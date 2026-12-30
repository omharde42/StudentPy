# Python Coding Practice — 10 Questions

## 1. Reverse a string without using slicing

**Solution:**

```python
def reverse_text(text):
    characters = []
    for character in text:
        characters.append(character)
    characters.reverse()
    return "".join(characters)

print(reverse_text("python"))  # nohtyp
```

**Explanation:** The loop copies characters into a list, which is reversed
in place; `join` builds the resulting string. Time is `O(n)` and extra space
is `O(n)`.

**Why useful:** It tests iteration, string immutability, and basic complexity
analysis.

## 2. Check whether a phrase is a palindrome

**Solution:**

```python
def is_palindrome(text):
    cleaned = "".join(character.casefold() for character in text
                      if character.isalnum())
    return cleaned == cleaned[::-1]

print(is_palindrome("A man, a plan, a canal: Panama"))  # True
```

**Explanation:** Normalization removes punctuation and ignores case before
comparing the string with its reverse. Time and extra space are `O(n)`.

**Why useful:** Interviewers often expect you to clarify whether spaces,
punctuation, and letter case should count.

## 3. Count character frequencies in a string

**Solution:**

```python
from collections import Counter

def character_counts(text):
    return Counter(text)

print(character_counts("banana"))  # Counter({'a': 3, 'n': 2, 'b': 1})
```

**Explanation:** `Counter` is a dictionary-like standard-library tool that
counts hashable items in one pass. Time is `O(n)`; space is `O(k)` for `k`
distinct characters.

**Why useful:** Frequency maps are a reusable pattern for anagrams, duplicate
detection, and data summaries.

## 4. Remove duplicates while preserving order

**Solution:**

```python
def unique_in_order(values):
    seen = set()
    result = []
    for value in values:
        if value not in seen:
            seen.add(value)
            result.append(value)
    return result

print(unique_in_order([3, 1, 3, 2, 1]))  # [3, 1, 2]
```

**Explanation:** The set gives average `O(1)` membership checks while the
result list retains first-seen order. Overall expected time is `O(n)` and
space is `O(n)`. Items must be hashable.

**Why useful:** It demonstrates how to combine a set's fast lookup with a
list's ordered output.

## 5. Find the second-largest distinct number

**Solution:**

```python
def second_largest(values):
    largest = second = None
    for value in values:
        if value == largest or value == second:
            continue
        if largest is None or value > largest:
            second, largest = largest, value
        elif second is None or value > second:
            second = value
    if second is None:
        raise ValueError("Need at least two distinct values")
    return second

print(second_largest([4, 9, 9, 2]))  # 4
```

**Explanation:** One pass keeps the two greatest distinct values. It handles
negative numbers and duplicates; time is `O(n)` and extra space is `O(1)`.

**Why useful:** It tests edge-case handling and the ability to improve on
sorting the entire list.

## 6. Find two indices whose values add to a target

**Solution:**

```python
def two_sum(values, target):
    earlier = {}
    for index, value in enumerate(values):
        needed = target - value
        if needed in earlier:
            return earlier[needed], index
        earlier[value] = index
    return None

print(two_sum([2, 7, 11, 15], 9))  # (0, 1)
```

**Explanation:** At each position, the dictionary checks whether the needed
complement appeared earlier. Expected time is `O(n)` and space is `O(n)`.

**Why useful:** This classic question shows how a hash map can reduce a
quadratic pair search to a one-pass solution.

## 7. Merge two already-sorted lists

**Solution:**

```python
def merge_sorted(left, right):
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged

print(merge_sorted([1, 4, 8], [2, 3, 9]))  # [1, 2, 3, 4, 8, 9]
```

**Explanation:** Two pointers select the next smallest value. Time is
`O(n + m)` and output space is `O(n + m)`.

**Why useful:** This is the core merge step in merge sort and a useful
multi-source data-processing pattern.

## 8. Return the first non-repeating character

**Solution:**

```python
from collections import Counter

def first_unique(text):
    counts = Counter(text)
    for character in text:
        if counts[character] == 1:
            return character
    return None

print(first_unique("swiss"))  # w
```

**Explanation:** The first pass counts characters; the second pass preserves
input order and returns the first count of one. Time is `O(n)` and space is
`O(k)`.

**Why useful:** It checks whether you can combine a frequency map with an
order-sensitive requirement.

## 9. Flatten a one-level nested list

**Solution:**

```python
def flatten_once(groups):
    return [item for group in groups for item in group]

print(flatten_once([[1, 2], [], [3]]))  # [1, 2, 3]
```

**Explanation:** The nested comprehension iterates through each inner
collection and then each item. It flattens one level only; recursively
nested structures need a recursive or iterative traversal.

**Why useful:** It tests comprehension fluency and the ability to clarify
the shape of input data before choosing an algorithm.

## 10. Read a large text file and count its lines

**Solution:**

```python
def count_lines(path):
    with open(path, encoding="utf-8") as file:
        return sum(1 for _ in file)
```

**Explanation:** Iterating over a file reads it line by line instead of
loading all contents into memory. The context manager closes the file even
if an error occurs. Runtime is `O(n)` in file size and extra memory is `O(1)`
apart from the current line.

**Why useful:** This demonstrates safe resource handling and memory-aware
processing for files larger than available RAM.
