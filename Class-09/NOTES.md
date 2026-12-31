# Class 9 Python Notes: Start with the Fundamentals

These notes introduce Python from the beginning. Read a section, run a related
example in this folder, then try the practice prompt without looking at a
solution. The examples here use standard Python 3 and need no extra packages.

## What is Python?

Python is a general-purpose programming language: people use it to automate
tasks, build websites, analyze data, write games, and solve problems. Its
readable syntax makes it a good first language, but it is also used in
professional software.

You write instructions in a `.py` file. The Python interpreter reads and runs
those instructions from top to bottom (unless control flow, a function, or an
exception changes what happens next).

```python
print("Hello, Python!")
```

`print` displays information. Text in quotes is a string. Python uses
indentation (spaces at the beginning of a line) to show which instructions
belong together; use four spaces consistently.

### Try these 5

1. Change the greeting to print your name and one thing you want to make with Python.
2. Predict the output of two `print` calls, then run them and compare.
3. Add a comment explaining what a short three-line program does.
4. Indent a line inside an `if` statement correctly and explain what the indentation means.
5. In your own words, describe the path from writing a `.py` file to seeing its output.

## 1. Variables and values

A variable is a name that refers to a value. `=` assigns a value; it does not
mean "is equal to" as it does in a math equation.

```python
student_name = "Mina"  # str: text
age = 14               # int: whole number
average = 87.5          # float: decimal number
is_ready = True         # bool: True or False
```

Names are case-sensitive, must not start with a digit, and should describe
their purpose. Use `snake_case` for ordinary variable and function names.
`type(value)` can help you inspect a value's type.

Common types:

| Type | Example | Use |
|---|---|---|
| `int` | `-3`, `0`, `42` | Whole numbers |
| `float` | `3.14` | Decimal numbers |
| `str` | `"Python"` | Text |
| `bool` | `True`, `False` | Yes/no conditions |

Python also has `None`, which represents the absence of a value. It is not the
same as `0`, `False`, or an empty string.

### Try these 5

1. Create variables for a book's title, page count, price, and whether you have read it; print each value and type.
2. Store a temperature as a float and increase it by 2.5.
3. Predict the types of `7`, `7.0`, `"7"`, and `False`.
4. Fix a variable name that starts with a digit and rename a one-letter variable descriptively.
5. Make a variable start as `None`, then assign it a real value after asking the user a question.

## 2. Input, output, and conversion

`input()` displays an optional prompt and returns the user's response as text.
Convert that text before doing arithmetic.

```python
name = input("Name: ")
age = int(input("Age: "))
print(f"{name} will be {age + 1} next year.")
```

`int("12")` and `float("2.5")` convert valid numeric text. `str(12)` converts
the number to text. Invalid text such as `int("twelve")` raises `ValueError`;
input validation and handling errors are covered in Class 12.

An f-string (such as `f"{name}"`) inserts values into text. Use `print` for
display; use `return` in a function when another part of the program needs the
result.

### Try these 5

1. Ask for a person's name and favorite color, then greet them with an f-string.
2. Ask for two whole numbers and print their sum.
3. Ask for a length and width as decimal numbers and print the rectangle area.
4. Ask for a birth year and estimate the person's age using the current year supplied as input.
5. Predict what happens for `int("hello")`; explain why validating input matters.

## 3. Operators and expressions

An expression combines values and operators to produce a value.

| Operators | Meaning |
|---|---|
| `+`, `-`, `*`, `/` | Add, subtract, multiply, divide |
| `//`, `%`, `**` | Floor division, remainder, exponent |
| `==`, `!=`, `<`, `<=`, `>`, `>=` | Comparisons; produce a Boolean |
| `and`, `or`, `not` | Combine or invert Boolean conditions |

For example, `17 // 5` is `3`, while `17 % 5` is `2`. Parentheses make intended
order explicit. `=` assigns; `==` compares.

```python
price = 24
discount = 5
print(price - discount)  # 19
print(price % 2 == 0)    # True
```

### Try these 5

1. Given a number of minutes, calculate whole hours and leftover minutes with `//` and `%`.
2. Convert a distance in kilometers to meters.
3. Calculate the total cost of three items and a fixed delivery fee.
4. Predict the results of `2 + 3 * 4`, `(2 + 3) * 4`, and `17 % 5`.
5. Ask for a number and print whether it is between 10 and 20 inclusive using comparisons and `and`.

## 4. Decisions with conditions

Use `if`, `elif`, and `else` when a program must choose between paths. The
condition must evaluate to `True` or `False`, and the indented body runs only
when its condition is true.

```python
score = 82
if score >= 90:
    result = "A"
elif score >= 70:
    result = "Pass"
else:
    result = "Keep practicing"
print(result)
```

Put the most specific or highest threshold first. Use `and` when all conditions
must hold and `or` when at least one must hold. Be careful with boundary values:
if passing is `score >= 50`, then exactly 50 passes.

Related examples: [Conditions](Conditions/) and
[input/output examples](Input-Output/).

### Try these 5

1. Ask for a number and report whether it is positive, negative, or zero.
2. Ask for an age and decide whether the person meets an age limit you choose.
3. Convert a numeric score into four grade bands, including exact boundary scores.
4. Ask for a year and identify leap years using the Gregorian calendar rules.
5. Make a calculator that handles `+`, `-`, `*`, and `/`, including division by zero.

## 5. Repetition with loops

A `for` loop visits each item in a sequence or range. `range(start, stop)` ends
before `stop`; its optional third value is the step.

```python
for number in range(1, 4):
    print(number)  # 1, 2, 3
```

A `while` loop repeats while its condition is true. Update the state used by
the condition, or the loop may never end.

```python
count = 3
while count > 0:
    print(count)
    count -= 1
```

`break` exits the nearest loop. `continue` skips to its next iteration. Nested
loops are useful for grids and patterns, but their work can grow quickly: two
loops each visiting `n` items perform about `n * n` iterations.

Related examples: [Loops](Loops/).

### Try these 5

1. Print the numbers from 1 through 20 with a `for` loop.
2. Ask for a positive integer `n` and calculate the sum from 1 through `n`.
3. Print a multiplication table for a number the user enters.
4. Keep asking for a password until the user enters the expected value; count attempts.
5. Print a right triangle of stars with a height entered by the user using nested loops.

## 6. Comments, errors, and debugging

Use `#` for a short comment that explains why a line is needed. A syntax error
means Python cannot parse the program; a runtime error occurs while it runs; a
logic error runs but produces the wrong answer. Read the traceback from the
bottom for the error type and inspect the indicated line. Test small inputs,
including zero, negative values, and boundary cases.

### Try these 5

1. Add a useful comment to a program without merely repeating the next line.
2. Intentionally misspell a variable name; read the traceback and correct the error.
3. Find and fix a program that prints the wrong result despite having valid syntax.
4. For an even-or-odd program, list tests for zero, a negative number, and an odd number.
5. Use `print` statements to trace a loop's counter and explain its final value.

## Practice path

1. **Beginner:** Modify [the even-or-odd exercise](Practice/01_even_or_odd.md)
   to also identify zero.
2. **Beginner:** Ask for three numbers and print their sum and average.
3. **Intermediate:** Print all numbers in a range divisible by both 3 and 5.
4. **Intermediate:** Read scores until the user enters `-1`, then print the
   count and average of the scores (do not include `-1`).
5. **Challenge:** Write a number-guessing game with a fixed secret number,
   helpful higher/lower hints, and a count of attempts.

For every prompt, first write down the input, expected output, and edge cases.
Trace a small example by hand before coding.

## What to learn next

Class 10 introduces reusable functions, strings, collections, and files.
Continue to [Class 10 notes](../Class-10/NOTES.md).

## 20 additional question examples

Try these class-level questions after reviewing the topics above. Each has a separate runnable Python file and matching notes page.

See the [20-question index](Practice-Questions/README.md).
