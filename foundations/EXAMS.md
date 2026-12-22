# Foundations exam room

[Lectures](../01-foundations.md) · [Labs](LABS.md) · [Mock A](#mock-a) · [Mock B](#mock-b) · [Final](#final-exam)

These are original practice papers. Set a timer. Work without notes or AI. Predict outputs on paper before touching the interpreter. Use Python for the programming questions and keep the tests you write. Stop when time expires and mark the first attempt separately from corrections.

## Mock A

**After lectures 1–3 · 25 minutes · 20 marks**

**A1 · Trace (4)** Write the exact output. Draw the two lists immediately before printing.

```python
a = [8]
b = a
a += [2]
b = b + [4]
print(a, b, a is b)
```

**A2 · Arithmetic (4)** Predict `-11 // 4` and `-11 % 4`. Reconstruct −11 from your answers and explain the difference from Java integer division.

**A3 · Diagnose (4)** A student writes `if score:` before printing a valid grade. Grades are integers 0–100 or `None`. Give a failing case, write the corrected condition and explain why it works.

**A4 · Program (8)** Given a list of integers called `values`, sum the nonnegative numbers before the first −1. Skip other negatives. Print the total and either `stopped` or `complete` on one line. Use loop `else`. Test `[3, -2, 4, -1, 9]`, `[]` and `[-1]`.

[Mark Mock A](KEY.md#mock-a)

## Mock B

**After lecture 5 · 35 minutes · 30 marks**

**B1 · Copying (6)** Predict both printed lists. Explain the difference between editing a row and replacing one. Give a one-line repair that isolates each row of integers.

```python
a = [[1], [2]]
b = a.copy()
b[0].append(3)
b[1] = [4]
print(a)
print(b)
```

**B2 · Calls (6)** For `def fee(base, /, *extras, rate=2): return base + sum(extras) * rate`, give the result or exception type for each call and justify it.

- `fee(5, 2, 3)`
- `fee(base=5)`
- `fee(5, *[2, 3], **{"rate": 0})`

**B3 · Debug (6)** Each call should collect a fresh list unless the caller provides one. Repair both issues below and write two tests, including one that passes an empty list explicitly.

```python
def collect(value, bucket=[]):
    bucket.append(value)
    return bucket.sort()
```

**B4 · Program (12)** Write `leaders(rows)` for a list of `(name, mark)` pairs. Each name may occur several times. Keep its highest score, exclude students whose best is below 60 and return pairs ordered by descending score then ascending name. Do not mutate the input. Test empty input, ties and repeated names.

[Mark Mock B](KEY.md#mock-b)

## Final exam

**After both mocks · 75 minutes · 50 marks**
Spend 15 minutes on F1–F2, 20 on F3 and 40 on F4. Reserve the last five minutes of F4 for your tests.

**F1 · Short answers (10)** Give the result and one sentence of reasoning for each independent expression.

1. `"Python"[::-2]`
2. `[] or 7`
3. `len(set([1, True, 1.0]))`
4. `list(zip([1, 2], ["A"], strict=True))`
5. `[i * i for i in range(5) if i % 2]`

**F2 · Recursion (6)** Trace `count([0, 2, 0])` all the way to its base case. Give the returned value, then replace the recursion with a single pass. Explain one cost of the original.

```python
def count(xs):
    if not xs:
        return 0
    return (xs[0] == 0) + count(xs[1:])
```

**F3 · Command parser (12)** Write `decode(parts)` using `match`. Accept `["add", n]` for a positive integer excluding booleans, returning n. Accept `["reset"]` as zero. Return `None` otherwise. Inputs are lists. Test 0, True, an extra item, a valid add and reset. Explain why a bare capture pattern is dangerous for a command name.

**F4 · Campus shuttle report (22)** Write `report(rows, /, *, minimum=2)`. Each row is a pair of strings `(route, riders)`. Strip and uppercase routes. A valid route is nonempty. Strip riders and accept one or two ASCII digits, including zero. Ignore invalid rows but retain their one-based positions. Sum riders by route, then keep totals at least `minimum`. Return `(ranked_pairs, rejected_positions)`. Order by decreasing total, then alphabetical route. Leave the input unchanged.

```python
rows = [(" b ", "2"), ("A", "3"), ("B", "1"), ("", "8"),
        ("C", "0"), ("D", "-1"), ("E", "১০")]
# Expected with the default minimum
# ([("A", 3), ("B", 3)], [4, 6, 7])
```

Write at least three additional tests. Explain why filtering before summing would be wrong and give a time bound in terms of rows and distinct routes, assuming bounded field lengths and average dictionary performance.

[Mark the final](KEY.md#final-exam)

## After marking

Use 16/20, 24/30 and 40/50 as suggested targets. Record every missed question with your prediction, actual result, underlying rule and a new counterexample. Redo missed questions after 48 hours with changed inputs. Then demonstrate the [grade analyzer](LABS.md#project-defense) without notes.
