# Python Foundations · From C or Java to Python

[Roadmap](README.md) / Stage 1 of 4 · **5 lectures · 25 drills · 5 labs · 2 mock papers · 1 final**

**Opening question** — If you copy a list of students and edit a mark in the copy, can the original change? By the end of this course you should be able to draw exactly when that happens and build a grade analyzer that avoids it.

[Lab workbook](foundations/LABS.md) · [Exam room](foundations/EXAMS.md) · [Grade analyzer](PROJECTS.md#project-1) · [Progress](PROGRESS.md)

## Study plan

Use Python 3.11 or newer. Run `python3 --version` in a terminal or `py --version` on Windows. No packages are required. Use [Python Tutor](https://pythontutor.com/visualize.html) for short traces with fictional data.

Plan two 45-minute sessions per lecture. First, predict the example on paper, run it and explain any surprise. Next, do the numbered drills and the matching lab. The next day, redo one missed question from memory.

| Lecture | Show that you can |
|---|---|
| [1 · Objects](#1-names-and-objects) | Draw mutation and rebinding |
| [2 · Values](#2-numbers-strings-and-input) | Preserve zero while validating input |
| [3 · Decisions](#3-control-flow) | Trace an early exit, then try Mock A |
| [4 · Data](#4-collections) | Choose a collection and justify its copying cost |
| [5 · Functions](#5-functions) | Design a predictable interface, then try Mock B |
| [Final](foundations/EXAMS.md#final-exam) | Solve an unfamiliar problem and defend your project |

**Optional reading** · References match Eric Matthes, *Python Crash Course* (2016), David Beazley, *Python Distilled* (2022), and Al Sweigart, *Invent Your Own Computer Games with Python* (3rd edition). Every lecture has a free route. In the [author’s free fourth edition](https://inventwithpython.com/invent4thed/), follow game titles as numbering differs. Use current Python 3 syntax for older examples.

## 1. Names and objects

[CS50P video · Variables](https://cs50.harvard.edu/python/weeks/0/) · [Ned Batchelder on names](https://nedbatchelder.com/text/names.html) · [Problem set 0](https://cs50.harvard.edu/python/psets/0/)

**Books** · Crash Course 1–2 · Distilled 1.1–1.3, 4.1–4.4, 4.7 · Invent 2–3.

### What does assignment do?

Type `2 + 3` at the `>>>` prompt. Save the same expression in `first.py` and run `python3 first.py`. The shell displays a result. The script needs `print(2 + 3)` to display it. Use four spaces per indentation level. A dedent closes a block. For a traceback, read the final exception first and inspect the indicated line.

In C, a variable declared as an integer has a fixed type. In Python the object has a type and a name can later refer to an entirely different kind of object. Imagine Java object references without a fixed declared type for the name.

```python
marks = [60]
saved = marks
marks.append(80)
marks = [90]
print(saved, marks, saved is marks)
```

<details><summary>Draw the objects before revealing the trace</summary>

| After | marks points to | saved points to |
|---|---|---|
| Assignment to saved | A `[60]` | A `[60]` |
| Append | A `[60, 80]` | A `[60, 80]` |
| Reassignment | B `[90]` | A `[60, 80]` |

Output is `[60, 80] [90] False`. Replace the last assignment with `marks[:] = [90]`. Both names still point to A, so both show `[90]` and identity is true. Use `==` for values and `is None` for a missing value. Compare `type(True)` and `isinstance(True, int)` before writing a strict integer validator.

</details>

### Your turn

Topic | Free lesson | Try it yourself
---|---|---
1.1 | [Run a script](https://docs.python.org/3/tutorial/interpreter.html) | Run a file and then paste its last expression into the REPL. Which prints a value?
1.2 | [Layout and naming](https://peps.python.org/pep-0008/) | Repair a mixed-indent block and rename a Java-style method.
1.3 | [Aliases](https://docs.python.org/3/tutorial/classes.html#a-word-about-names-and-objects) | Draw the arrows after b = a, then after b = [].
1.4 | [Identity and types](https://docs.python.org/3/reference/datamodel.html#objects-values-and-types) | Compare two separate empty lists with == and is. Test None separately.

**[Lab 1 →](foundations/LABS.md#lab-1)** · [Study plan](#study-plan)

## 2. Numbers, strings and input

[CS50P video](https://cs50.harvard.edu/python/weeks/0/) · [CS50P notes · Strings and arithmetic](https://cs50.harvard.edu/python/notes/0/) · [Numeric types](https://docs.python.org/3/library/stdtypes.html#numeric-types-int-float-complex) · [Tip Calculator](https://cs50.harvard.edu/python/psets/0/tip/)

**Books** · Crash Course 2 and 7 · Distilled 1.4, 1.6, 2.1–2.8, 2.18 · Invent 3–5.

### Why did a real zero disappear?

`input()` returns text. A blank mark may mean “absent”, while zero is a real score. Use a separate sentinel for absence.

```python
raw = " 0 "
text = raw.strip()
score = int(text) if text.isascii() and text.isdecimal() else None
print(score or "absent")
print("absent" if score is None else f"{score:03d}")
```

<details><summary>Predict both lines, then check</summary>

The first prints `absent`, the second `000`. The operator `or` returns an operand. Zero, empty strings and empty containers are false in a Boolean context. Short-circuiting means `n != 0 and total / n > 60` skips division when n is zero. This snippet checks syntax only. Add a range check in Lab 2.

</details>

For integers, `/` produces a float. Floor division rounds down, so `-7 // 3` is −3 and `-7 % 3` is 2. Check `a == (a // b) * b + a % b` for nonzero integer b. In C and Java, integer division truncates toward zero. Python integers grow as needed. Binary floats approximate many decimals. `round(2.5)` picks the even neighbor. Store exact fares as integer poisha.

Predict `(2 + 3j).imag`, `5 & 3` and `2 ** 3 ** 2` (3.0, 1 and 512). Compare `len("\n")` with `len(r"\n")`. Slices exclude the stop index, so `"CSE115"[:3]` gives the department.

### Your turn

Topic | Free lesson | Try it yourself
---|---|---
2.1 | [Floating point](https://docs.python.org/3/tutorial/floatingpoint.html) | Explain why 0.1 + 0.2 differs from 0.3. Try math.isclose.
2.2 | [Operators](https://docs.python.org/3/reference/expressions.html#operator-precedence) | Predict -7 // 3 and -7 % 3, then reconstruct -7.
2.3 | [Truth and short circuits](https://docs.python.org/3/library/stdtypes.html#truth-value-testing) | Guard division by zero with and. What value does an empty list or 5 return?
2.4 | [String slicing](https://docs.python.org/3/tutorial/introduction.html#text) | Turn " cse115 " into "CSE-115" with strip, slices and an f-string.
2.5 | [Input and formatting](https://docs.python.org/3/tutorial/inputoutput.html) | Read two fares as text, reject invalid values and print the total to two decimals.

**[Lab 2 →](foundations/LABS.md#lab-2)** · [Study plan](#study-plan)

## 3. Control flow

[CS50P video · Conditionals](https://cs50.harvard.edu/python/weeks/1/) · [Loops](https://cs50.harvard.edu/python/weeks/2/) · [Pattern tutorial](https://peps.python.org/pep-0636/) · [Problem set 1](https://cs50.harvard.edu/python/psets/1/) · [Problem set 2](https://cs50.harvard.edu/python/psets/2/)

**Books** · Crash Course 4, 5 and 7 · Distilled 1.5, 1.12, 3.1–3.3 · Invent 4 and 8. Use the pattern tutorial for modern matching.

### How can a loop prove there was no match?

A `for` takes values from an iterable. Use `while` when a condition controls how many attempts remain. Put the narrowest branch first when several conditions overlap. A chained comparison evaluates the middle expression once.

```python
marks = [75, None, 0, 101, 90]
for row, mark in enumerate(marks, start=1):
    if mark is None:
        continue
    if not 0 <= mark <= 100:
        print("Invalid row", row)
        break
else:
    print("Scan complete")
```

<details><summary>Trace all five rows</summary>

Row 1 passes. Row 2 skips the rest of its iteration. Row 3 is valid. Row 4 prints `Invalid row 4` and stops before row 5. The loop’s `else` runs on normal exhaustion, including empty input. Replace 101 with 100. Replacing `continue` with `pass` would let None reach the numeric comparison.

</details>

```python
command = ["add", 0]
match command:
    case ["add", int(n)] if n >= 0:
        print(n)
    case _:
        print("Invalid command")
```

The first matching case with a true guard wins. Try a string count, a negative count and a third item. A bare name captures a value. Quote literal commands.

### Your turn

Topic | Free lesson | Try it yourself
---|---|---
3.1 | [Branches](https://docs.python.org/3/tutorial/controlflow.html#if-statements) | Classify a mark at 59, 60 and 61 with a pass cutoff of 60.
3.2 | [Loops and ranges](https://docs.python.org/3/tutorial/controlflow.html#the-range-function) | Print every even number from 2 through 10 inclusive.
3.3 | [Loop else](https://docs.python.org/3/tutorial/controlflow.html#break-and-continue-statements) | Find the first negative mark. Use loop else for the all-valid case.
3.4 | [Iteration patterns](https://docs.python.org/3/tutorial/datastructures.html#looping-techniques) | Pair students with marks using zip(strict=True). Number rows from 1.
3.5 | [Pattern matching](https://docs.python.org/3/tutorial/controlflow.html#match-statements) | Match a two-item command such as ["add", 3]. Reject negative counts with a guard.

**[Lab 3 →](foundations/LABS.md#lab-3)** · [Study plan](#study-plan)

## 4. Collections

[MIT video · Aliasing and cloning](https://ocw.mit.edu/courses/6-0001-introduction-to-computer-science-and-programming-in-python-fall-2016/resources/lecture-5-tuples-lists-aliasing-mutability-and-cloning/) · [Composing Programs · Mutable data](https://www.composingprograms.com/pages/24-mutable-data.html) · [Grocery List](https://cs50.harvard.edu/python/psets/3/grocery/)

**Books** · Crash Course 3–4 and 6 · Distilled 1.8–1.11, 2.9–2.14, 4.4 · Invent 9 and 9½.

### Which structure preserves the information you need?

A list remembers order and repeats. A tuple groups fixed fields but can contain a mutable list. A dictionary maps hashable keys to values in insertion order. A set keeps unique hashable values without a promised display order. Use a frozenset for an immutable set key. List membership scans up to n values. Set and dictionary lookups usually take constant time, but building an index costs time and memory.

```python
sections = [["A", "B"], ["B"]]
backup = sections.copy()
sections[0].append("C")
counts = {}
for group in sections:
    for name in group:
        counts[name] = counts.get(name, 0) + 1
print(backup[0], counts)
print({name for name, count in counts.items() if count > 1})
```

<details><summary>Check the output and repair the backup</summary>

The first line prints `['A', 'B', 'C'] {'A': 1, 'B': 2, 'C': 1}`. The second prints `{'B'}`. Only the outer list was copied. For this shape, `[row.copy() for row in sections]` isolates the rows. For deeper mutable data consider `copy.deepcopy`.

</details>

Try `first, *middle, last = [1, 2, 3, 4]`. The middle is a list. Compare `[[0] * 2] * 3` with `[[0] * 2 for _ in range(3)]` after assigning 9 to the top-left cell.

### Your turn

Topic | Free lesson | Try it yourself
---|---|---
4.1 | [Lists](https://docs.python.org/3/tutorial/datastructures.html#more-on-lists) | Sort a copy of a score list and prove the original order survived.
4.2 | [Tuple unpacking](https://docs.python.org/3/tutorial/datastructures.html#tuples-and-sequences) | Unpack first, middle and last stops from a five-stop route.
4.3 | [Dictionaries](https://docs.python.org/3/tutorial/datastructures.html#dictionaries) | Count course requests, including an unseen code.
4.4 | [Sets](https://docs.python.org/3/tutorial/datastructures.html#sets) | Find shared courses and courses taken by just one of two students.
4.5 | [Comprehensions](https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions) | Flatten two sections into a list of passing marks.
4.6 | [Copy depth](https://docs.python.org/3/library/copy.html) | Mutate one inner list after a shallow copy. Repeat with deepcopy and draw both graphs.

**[Lab 4 →](foundations/LABS.md#lab-4)** · [Study plan](#study-plan)

## 5. Functions

[MIT video · Functions](https://ocw.mit.edu/courses/6-0001-introduction-to-computer-science-and-programming-in-python-fall-2016/resources/lecture-4-decomposition-abstraction-and-functions/) · [Higher-order functions](https://www.composingprograms.com/pages/16-higher-order-functions.html) · [CodingBat Python practice](https://codingbat.com/python)

**Books** · Crash Course 8 · Distilled 1.13, 5.1–5.10, 5.12–5.16 · Invent 6.

### Who owns a function’s result?

Python binds parameters to supplied objects. Reassigning a parameter changes that local binding. Mutating a shared list changes what the caller sees. A default expression runs once when Python executes the definition.

```python
def record(mark, history=[]):
    history.append(mark)
    return history

first = record(70)
second = record(90)
print(first, second, first is second)
```

<details><summary>Diagnose the bug before revealing the repair</summary>

Both names show `[70, 90]` and identity is true. Set `history=None` and inside the function use `if history is None:` followed by an indented `history = []`. Using `history or []` discards a caller’s deliberately supplied empty list.

</details>

```python
def passing(marks, /, *, cutoff=60):
    """Return a new list without changing the caller's marks."""
    return [m for m in marks if m >= cutoff]

args = ([59, 60, 80],)
options = {"cutoff": 60}
print(passing(*args, **options))
```

The slash makes marks positional-only. The star makes cutoff keyword-only. A definition can collect extra positional values into `*args` and named values into `**kwargs`. At a call site those operators unpack. Try `passing([60], 60)` and explain why the body never runs.

In `sorted(rows, key=lambda row: (-row[1], row[0]))`, a callback computes a key for each pair. For recursion, trace `total([2, 3])` as `2 + total([3])`, then `2 + 3 + total([])`. Return 0 for the empty case. Prefer `sum` for long lists because recursive slicing copies data and consumes stack frames.

### Your turn

Topic | Free lesson | Try it yourself
---|---|---
5.1 | [Parameters and returns](https://docs.python.org/3/tutorial/controlflow.html#defining-functions) | Write a documented mean function. Decide how empty input behaves.
5.2 | [Calling conventions](https://docs.python.org/3/tutorial/controlflow.html#special-parameters) | Make marks positional-only and the pass threshold keyword-only. Try a bad call.
5.3 | [Argument unpacking](https://docs.python.org/3/tutorial/controlflow.html#unpacking-argument-lists) | Call a function with a tuple of scores and a dictionary of options.
5.4 | [Mutable defaults](https://docs.python.org/3/tutorial/controlflow.html#default-argument-values) | Call a function with a list default twice. Fix the shared state using None.
5.5 | [Callbacks and sorting](https://docs.python.org/3/howto/sorting.html) | Sort tied marks by name. Then write a recursive sum with an empty base case.

**[Lab 5 →](foundations/LABS.md#lab-5)** · [Study plan](#study-plan)

[Final exam](foundations/EXAMS.md#final-exam) · [Grade analyzer](PROJECTS.md#project-1) · [Next stage](02-programs.md)
