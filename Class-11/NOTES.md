# Class 11 Python Notes: Problem-Solving Tools

This class combines familiar Python with more powerful abstractions. It is
fine to use a loop instead of a compact functional expression; choose the
version that you and your reader can understand and test.

## 1. Sets

A set stores distinct hashable values. It is useful for uniqueness and fast
membership checks; it does not promise a meaningful display order.

```python
colors = {"red", "blue", "red"}
print(len(colors))  # 2
colors.add("green")
```

Set operations express relationships directly:

```python
left = {1, 2, 3}
right = {3, 4}
print(left | right)  # union: {1, 2, 3, 4}
print(left & right)  # intersection: {3}
print(left - right)  # difference: {1, 2}
```

Use `.discard(value)` when a missing value is okay, or `.remove(value)` when a
missing value should be an error. Empty set syntax is `set()`, because `{}` is
an empty dictionary. See [Sets](Sets/).

### Try these 5

1. Convert a list with repeated values to a set and compare the two lengths.
2. Given two sets of club members, find members in both clubs and members in either club.
3. Find values that appear in the first set but not the second.
4. Check whether a list of words contains any duplicates using a set.
5. Given two lists of student IDs, find IDs present in exactly one list using symmetric difference.

## 2. Functions beyond the basics

Functions can return multiple values (Python packages them as a tuple), accept
an arbitrary number of positional arguments with `*args`, and accept
keyword-named arguments with `**kwargs`.

```python
def summarize(first, *rest):
    values = (first, *rest)
    return min(values), max(values)

smallest, largest = summarize(8, 3, 10)
```

A local variable is created inside a function. A global variable is defined at
module level; prefer passing a value into a function and returning a result
instead of changing global state. This makes behavior easier to test.

Lambda expressions are small anonymous functions, often used as a `key`:
`sorted(records, key=lambda record: record["score"])`. Use `map` to transform
each item and `filter` to keep matching items; list comprehensions are often
more readable for simple cases:
`[number * 2 for number in numbers if number > 0]`.

See [Advanced Functions](Advanced-Functions/).

### Try these 5

1. Write a function that accepts any count of numbers and returns their sum using `*args`.
2. Write a function that accepts named settings with `**kwargs` and prints keys in sorted order.
3. Sort a list of dictionaries by a selected field using a `lambda` key.
4. Use a list comprehension to make a list of squares for positive even numbers only.
5. Rewrite a short `map` or `filter` example as a loop, and compare which version is clearer.

## 3. Recursion

Recursion is when a function solves a problem by calling itself on a smaller
version of that problem. Every recursive solution needs:

1. A **base case** that returns without another recursive call.
2. A **progress step** that makes the next input closer to the base case.

For factorial, `0!` is `1`, and `n! = n * (n - 1)!` for positive `n`.
Recursion can make tree-shaped problems natural, but Python limits call-stack
depth; loops are often better for simple repetition.

Before using recursion, test the base case, a small input, and invalid input.
See [the recursive factorial example](Advanced-Functions/06_recursive_function.py).

### Try these 5

1. Trace the factorial function for input 4 and write down every call and return.
2. Write a recursive function that sums integers from 1 through `n`, with a base case.
3. Write a recursive function that reverses a short string; explain how each call gets smaller.
4. Add input validation to a recursive function so negative input is rejected.
5. Compare recursive and iterative factorial for correctness and explain Python's recursion limit.

## 4. Modules and imports

A module is a Python file that can provide reusable functions, classes, and
values. Import standard-library modules by name:

```python
import math
print(math.sqrt(81))

from statistics import median
print(median([2, 9, 4]))
```

Use `import module` when the qualified name (`math.sqrt`) improves clarity;
use `from module import name` when the selected name is clear. An alias such
as `import datetime as dt` can shorten a long name. Avoid naming your own file
`math.py`, `random.py`, or another standard module's name, because it can
shadow that module.

`if __name__ == "__main__":` lets a file run its demonstration when executed
directly without running that section when imported. See [Modules](Modules/).

### Try these 5

1. Use `math` to calculate the square root and ceiling of a user-provided number.
2. Use `statistics` to find the mean and median of a list of scores.
3. Import `datetime` with an alias and print today's date.
4. Move a helper function into a separate module and import it from another file.
5. Add an `if __name__ == "__main__":` section and verify importing the module does not run its demo.

## 5. Number and string problem patterns

- **Digit processing:** Use `% 10` to get the last digit and `// 10` to remove
  it. Handle zero deliberately; a loop conditioned on `number > 0` executes
  zero times for input zero.
- **Primality:** A number `n > 1` is prime if no integer from 2 through
  `sqrt(n)` divides it. Checking beyond the square root is unnecessary:
  factors come in pairs.
- **GCD:** Euclid's algorithm repeatedly replaces `(a, b)` by `(b, a % b)`
  until `b` is zero. It takes logarithmic iterations.
- **Fibonacci:** Repeatedly keep the previous two values to generate the next;
  this avoids recalculating the same values recursively.
- **Palindrome:** Normalize only what the problem says to ignore (for example,
  letter case or spaces), then compare with the reverse.
- **Anagram:** Normalize as specified, then compare character counts. Sorting
  both strings is simpler but takes `O(n log n)` time; counting can take
  `O(n)` time.

See [Number Logic](Number-Logic/), [String examples](Strings/), and
[the sorted-list merge](Lists/merge_sorted_lists.py).

### Try these 5

1. List all prime numbers up to a given limit, handling limits below 2.
2. Find the GCD of two non-negative integers using Euclid's algorithm.
3. Generate the first `n` Fibonacci numbers iteratively, including the zero-term case.
4. Check whether two phrases are anagrams after normalizing case and spaces.
5. Merge two sorted lists and count how many comparisons the merge makes.

## 6. Start analyzing runtime

Big-O describes how an algorithm's resource use grows with input size; it is
not a stopwatch measurement.

| Pattern | Typical time |
|---|---|
| One pass through `n` values | `O(n)` |
| Two nested passes over `n` values | `O(n²)` |
| Binary search in sorted data | `O(log n)` |
| Sorting `n` values | `O(n log n)` |
| Set/dictionary lookup | Average `O(1)` |

State assumptions: for example, dictionary lookup is average-case, and a
nested loop over differently sized inputs may be `O(n * m)`, not `O(n²)`.
Also consider extra memory.

Example: searching every item once is `O(n)`. Checking every pair with two
nested loops is `O(n²)`. If a dictionary lets you replace the inner scan with
an average-case lookup, a pair-search problem may improve from `O(n²)` to
`O(n)` time at the cost of `O(n)` extra space.

### Try these 5

1. State the time complexity of a loop that visits each of `n` values once.
2. Count how many times the inner body runs in two loops over `n` items.
3. Compare searching a list for each query with storing its values in a set first.
4. Explain the time and extra space used when sorting a list of `n` values.
5. For merging lists of lengths `n` and `m`, express the time complexity in both variables.

## Practice path

1. **Beginner:** Remove duplicates from a list while preserving original
   order. (A set tracks values already seen.)
2. **Intermediate:** Count how often each word appears, ignoring case and
   surrounding whitespace.
3. **Intermediate:** Implement iterative Euclidean GCD and explain why it
   stops.
4. **Challenge:** Merge two already-sorted lists in one pass; state its time
   and extra-space costs.
5. **Challenge:** Compare an iterative and recursive Fibonacci solution.
   Explain why naive recursion repeats work.

Then try the [competitive-programming practice guide](../Bonus-Python/NOTES.md).

## What to learn next

Class 12 applies Python to robust input handling, files, data structures, and
SQL databases. Continue to [Class 12 notes](../Class-12/NOTES.md).

## 20 additional question examples

Try these class-level questions after reviewing the topics above. Each has a separate runnable Python file and matching notes page.

See the [20-question index](Practice-Questions/README.md).
