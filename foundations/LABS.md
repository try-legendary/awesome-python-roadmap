# Foundations lab workbook

[Lectures](../01-foundations.md) · [Exam room](EXAMS.md)

Download the repository with **Code → Download ZIP** and extract it, or clone it. From the repository root run the following commands. On Windows use `py` in place of `python3`.

```sh
cd foundations
python3 check.py 1
```

Start in [labs.py](labs.py). The starter functions intentionally do nothing, so expect failures. Some empty cases may pass by accident. Replace one `pass` at a time. Each function returns its answer, without printing or asking for input. The provided `def` line names your inputs. Indent your code inside it and use `return` to send a result back.

Run `python3 check.py 2` for Lab 2, and so on. Run `python3 check.py` for all 11 checks. Read the last failing assertion, compare actual with expected and reproduce that input by hand. After each lab add a new example to [check.py](check.py). Keep your own work separate from the [reference solutions](solutions.py), which you can run with `python3 check.py --reference`.

## Lab 1

**Freeze a grade list.** In `snapshot`, take a flat list of integers and return an independent list in the same order. If the teacher appends 99 to the original, the saved copy must stay unchanged.

- Example — `[60, 0]` gives `[60, 0]` with a different identity.
- Explain why `return marks` fails. Try an empty list.
- Extension — Repeat with nested rows. Which object needs another copy?

## Lab 2

**Read a mark.** In `parse_mark`, strip surrounding whitespace. Accept one to three ASCII digits whose integer value is 0–100. Return an integer or `None` for invalid input. This exercise uses a deliberately narrow input format.

- `" 007 "` gives 7. `"0"` gives 0. `"0000"`, `"+1"`, `"১০"` and `"60.0"` are invalid.
- Hint — Check length, `isascii()` and `isdecimal()` before conversion.
- Extension — Design a second parser that accepts Bengali decimal digits. Explain how its contract changes.

## Lab 3

**Locate a bad row.** In `first_invalid`, scan a list of integers from left to right. Return the first position outside 0–100, counting from one. Return `None` if all values are valid or the list is empty.

- `[0, 100, -1, 110]` gives 3. Explain why position 4 never needs inspection.
- Trace the current row, mark and range check. Try an invalid first row.
- Extension — Return every invalid position. Which early exit must disappear?

## Lab 4

**Count registrations.** In `frequencies`, normalize each string by stripping whitespace and converting to uppercase. Skip empty results. Return a fresh dictionary without changing the input.

- `[" cse ", "CSE", "", "mat"]` gives `{"CSE": 2, "MAT": 1}`.
- Hint — Use `counts.get(key, 0)` before adding one.
- Extension — Report every course tied for first in alphabetical order. Handle no courses.

## Lab 5

**Summarize a section.** In `summarize`, assume all marks are valid integers. Return a tuple containing count, unrounded mean and number at or above the cutoff. Preserve input order. The cutoff defaults to 60 and must be passed by keyword.

- `summarize([60, 0, 90])` gives `(3, 50.0, 2)`. Empty input gives `(0, None, 0)`.
- Explain why changing the cutoff changes only the last field.
- Extension — Use a callback to choose a different pass rule. Test the same marks with two rules.

## Project defense

Combine Labs 2 and 5 for the [grade analyzer](../PROJECTS.md#project-1). Split the raw line on commas, keep the rejected positions, and compute minimum and maximum only for nonempty data. Distinguish a syntax error from a value above 100. Use the Lab 2 input format and document it.

Score yourself out of 20. Award 4 each for correct validation, accurate summaries, clear rejection messages, meaningful boundary tests and a live explanation of why zero survives. Change the cutoff during the demo. Aim for 16 or more and fix any crash before moving on.
