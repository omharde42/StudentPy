# Class 10 Python Notes: Reuse and Organize Data

These notes build on variables, conditions, loops, and input/output. Each
topic links to this class's runnable examples. Try changing the example data
and explaining the result before moving to the next topic.

## 1. Functions

A function is a named, reusable block of code. Define it with `def`, give it
parameters for inputs, and use `return` to send a result back to its caller.

```python
def rectangle_area(width, height):
    return width * height

area = rectangle_area(4, 3)
print(area)  # 12
```

`print` displays a value; `return` makes a value available to later code.
Parameters belong in the definition; arguments are the values passed in a
call. A default parameter can supply an optional value:
`def greet(name="friend")`. Keyword arguments name a parameter in a call, for
example `greet(name="Sam")`.

Prefer functions that do one clear job. Test ordinary, boundary, and invalid
inputs. See [Functions](Functions/).

### Try these 5

1. Write a function that converts Celsius to Fahrenheit and returns the result.
2. Write a function with a default greeting name and call it with and without an argument.
3. Write a function that takes three numbers and returns their minimum and maximum.
4. Write a calculator function that takes two numbers and an operation; handle an unknown operation.
5. Refactor a repeated calculation into a function and test it with at least three inputs.

## 2. Strings

A string (`str`) is an immutable sequence of characters. Immutable means an
operation creates a new string instead of changing the original.

```python
word = "Python"
print(word[0])       # P
print(word[-1])      # n
print(word[1:4])     # yth
print(word[::-1])    # nohtyP
```

Indexes start at 0; negative indexes count from the end. A slice
`text[start:stop]` includes `start` and excludes `stop`. Useful operations
include `.lower()`, `.upper()`, `.strip()`, `.replace(old, new)`,
`.find(part)`, and `.count(part)`. A string's `.split()` produces a list;
`" ".join(words)` combines strings with a separator.

Text input may include spaces, so use `.strip()` when surrounding whitespace
should be ignored. Do not compare user-entered text without considering case
when case should not matter. See [Strings](Strings/).

### Try these 5

1. Ask for a sentence and print its length after trimming surrounding whitespace.
2. Count how many times a chosen letter appears, ignoring letter case.
3. Reverse a word using slicing, then solve the same task with a loop.
4. Determine whether a phrase is a palindrome after ignoring spaces and capitalization.
5. Split a sentence into words and join them with hyphens; explain what happens to punctuation.

## 3. Lists

A list is an ordered, mutable collection. It can hold values of different
types, though lists with one consistent kind of value are often easier to use.

```python
scores = [72, 90, 84]
scores.append(95)
scores[0] = 75
print(scores[1:3])
```

Indexing and slicing work like strings. Common methods: `.append(value)`,
`.extend(values)`, `.insert(index, value)`, `.remove(value)`, and `.pop()`.
`len(items)` gives the length; `sorted(items)` returns a new sorted list,
while `items.sort()` changes the existing list. Use `in` to test membership.

Avoid changing a list while iterating over it unless the behavior is
intentional. A loop over a list visits elements in order. See [Lists](Lists/).

### Try these 5

1. Read five scores into a list and print the highest, lowest, and average.
2. Given a list of numbers, create a second list containing only the even numbers.
3. Remove a requested item only if it exists; test both present and missing values.
4. Sort a copy of a list while preserving the original order in the original list.
5. Find the second-largest distinct number in a list; decide what to do if it does not exist.

## 4. Tuples

A tuple is an ordered, immutable collection. Use it when the group of values
should stay fixed, such as a coordinate or a pair of related values.

```python
point = (4, 7)
x, y = point  # unpack the two elements
```

Indexing, slicing, iteration, and `len` work similarly to lists. A one-item
tuple needs a trailing comma: `(5,)`. A tuple cannot be reassigned item by
item, but it can contain a mutable value such as a list; immutability is not
deep. See [Tuples](Tuples/).

### Try these 5

1. Store a 2D coordinate in a tuple and unpack it into `x` and `y`.
2. Create a one-item tuple and explain why `(5)` is not the same thing.
3. Given a tuple of temperatures, find its length, minimum, and maximum.
4. Return a student's name and score from a function as a tuple, then unpack the result.
5. Try changing an element in a tuple and describe the error; contrast with a list.

## 5. Dictionaries

A dictionary maps unique, hashable keys to values. It is useful for looking up
information by a meaningful key rather than by a numeric position.

```python
marks = {"Asha": 88, "Ben": 92}
marks["Asha"] = 90
marks["Chen"] = 85
print(marks.get("Dee", 0))
```

Use `mapping[key]` when the key is expected; it raises `KeyError` if absent.
Use `.get(key, default)` when absence is expected. `.keys()`, `.values()`, and
`.items()` expose keys, values, and key/value pairs. Iterate over `.items()`
when both parts are needed. Dictionary insertion order is preserved in modern
Python, but a dictionary is still best understood as a mapping, not a sorted
sequence.

Frequency counting is a common pattern:

```python
counts = {}
for item in ["red", "blue", "red"]:
    counts[item] = counts.get(item, 0) + 1
```

See [Dictionaries](Dictionaries/).

### Try these 5

1. Create a dictionary of three students and their scores; look up one student's score.
2. Ask for a name and use `.get()` to display a friendly message when it is not present.
3. Count the frequency of each character in a word using a dictionary.
4. Given a dictionary of scores, calculate the average and handle an empty dictionary.
5. Create a simple inventory mapping item names to quantities; update, add, and look up items.

## 6. Basic file handling

Use `with open(...)` so a file closes automatically, including when an error
occurs. Choose a mode explicitly: `"r"` reads, `"w"` replaces/creates, and
`"a"` appends. Text files should normally specify `encoding="utf-8"`.

```python
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("First line\n")

with open("notes.txt", "r", encoding="utf-8") as file:
    text = file.read()
```

`read()` loads all content, while iterating over the file processes it line by
line and can handle larger files more efficiently. Writing with `"w"` can
erase existing content; choose the mode deliberately. See
[File Handling](File-Handling/).

### Try these 5

1. Write three lines to a file, then reopen it and print all the contents.
2. Append a new line without erasing the lines already in the file.
3. Read a text file line by line and count how many lines it contains.
4. Search a file for a word without loading the complete file into memory.
5. Copy one text file to another and handle the case where the source file is missing.

## Practice path

1. **Beginner:** Write a function that returns the larger of two values.
2. **Beginner:** Count the vowels in a string, ignoring letter case.
3. **Intermediate:** Given a list of words, build a dictionary of word
   frequencies.
4. **Intermediate:** Store names and scores in a dictionary; find the
   top-scoring name and handle an empty dictionary.
5. **Challenge:** Read a text file and report its line, word, and character
   counts without loading the entire file into memory.

For each solution, explain why the chosen type fits the task and what happens
for empty input or repeated values.

## What to learn next

Class 11 studies sets, recursion, flexible functions, modules, and algorithmic
problem solving. Continue to [Class 11 notes](../Class-11/NOTES.md).

## 20 additional question examples

Try these class-level questions after reviewing the topics above. Each has a separate runnable Python file and matching notes page.

See the [20-question index](Practice-Questions/README.md).
