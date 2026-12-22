# Worked solutions and marking guide

[Back to the papers](EXAMS.md) · Give equivalent correct implementations full credit unless the question specifies a technique. Award each listed component independently.

## Mock A

**A1 · 4** — `[8, 2] [8, 2, 4] False`. Both names initially point to the same list. List `+=` extends that object. The later `+` creates a new list for b. Give 1 per list, 1 for identity and 1 for the drawing showing two objects.

**A2 · 4** — Quotient −3 and remainder 1. The check is `4 * (-3) + 1 == -11`. Floor rounds toward negative infinity while Java truncates toward zero, giving −2 for the quotient. Give 1 for each result, 1 for the check and 1 for the explanation.

**A3 · 4** — Zero is false in a condition, but it is a valid score. `if score is not None:` excludes only the missing sentinel. Give 1 for zero, 2 for the repair and 1 for why.

**A4 · 8** — Give 1 for initialization, 2 for stopping before adding −1, 1 for skipping other negatives, 1 for accumulation, 1 for loop else and 2 for the three verified outputs.

```python
total = 0
for value in values:
    if value == -1:
        print(total, "stopped")
        break
    if value < 0:
        continue
    total += value
else:
    print(total, "complete")
```

Expect `7 stopped`, `0 complete` and `0 stopped`. Checking for a negative before checking the sentinel would skip the stop signal.

## Mock B

**B1 · 6** — The outputs are `[[1, 3], [2]]` and `[[1, 3], [4]]`. A shared inner list receives the append. Replacing a slot affects only the separate outer list b. Use `b = [row.copy() for row in a]` before the edits. Give 2 for outputs, 2 for the explanation and 2 for the repair.

**B2 · 6** — Give 1 per result and 1 per explanation. The first gives 15 because the extras sum to 5 and the default rate is 2. The second raises `TypeError` because base is positional-only. The third gives 5 because the unpacked rate is zero.

**B3 · 6** — Give 2 for a fresh default, 2 for returning the sorted object and 1 per test. The list method `sort()` returns None. Check identity explicitly because an empty caller-owned list must be preserved.

```python
def collect(value, bucket=None):
    if bucket is None:
        bucket = []
    bucket.append(value)
    bucket.sort()
    return bucket

assert collect(3) == [3] and collect(1) == [1]
items = []
assert collect(2, items) is items and items == [2]
```

**B4 · 12** — Give 4 for best scores, 2 for the inclusive threshold, 3 for both sort keys, 1 for preserving input and 2 for tests.

```python
def leaders(rows):
    best = {}
    for name, mark in rows:
        if name not in best or mark > best[name]:
            best[name] = mark
    passed = [(name, mark) for name, mark in best.items() if mark >= 60]
    return sorted(passed, key=lambda pair: (-pair[1], pair[0]))

assert leaders([]) == []
assert leaders([("B", 60), ("A", 60)]) == [("A", 60), ("B", 60)]
assert leaders([("A", 80), ("A", 40), ("C", 59)]) == [("A", 80)]
```

## Final exam

**F1 · 10** — Give 1 for each result and 1 for its reason.

1. `"nhy"` takes indices 5, 3 and 1.
2. `7` follows a false empty list, so `or` returns its second operand.
3. `1` because these values compare equal and have equal hashes.
4. `ValueError` when list construction consumes the mismatched strict zip.
5. `[1, 9]` because the odd values 1 and 3 pass the filter before squaring.

**F2 · 6** — Calls receive `[0, 2, 0]`, `[2, 0]`, `[0]`, then `[]`. Results unwind as 0, 1, 1, 2. Use `sum(x == 0 for x in xs)`. Each slice copies the remaining list, giving quadratic total copying and linear recursion depth. Give 2 for calls, 1 for the result, 2 for the replacement and 1 for a cost.

**F3 · 12** — Give 3 for shapes and literals, 3 for positive integers excluding booleans, 2 for reset and fallback, 3 for tests and 1 for explaining that an unquoted name binds the incoming value instead of comparing it to the command string.

```python
def decode(parts):
    match parts:
        case ["add", n] if type(n) is int and n > 0:
            return n
        case ["reset"]:
            return 0
        case _:
            return None

assert decode(["add", 0]) is None
assert decode(["add", True]) is None
assert decode(["reset", 1]) is None
assert decode(["add", 3]) == 3
assert decode(["reset"]) == 0
```

**F4 · 22** — Give 2 for the interface and unchanged input, 4 for normalization and validation, 3 for positions, 4 for accumulation, 2 for threshold timing, 2 for ordering, 3 for additional tests and 2 for the explanation and complexity.

```python
def report(rows, /, *, minimum=2):
    totals = {}
    rejected = []
    for position, (route, raw) in enumerate(rows, start=1):
        code = route.strip().upper()
        text = raw.strip()
        valid = 1 <= len(text) <= 2 and text.isascii() and text.isdecimal()
        if not code or not valid:
            rejected.append(position)
            continue
        totals[code] = totals.get(code, 0) + int(text)
    ranked = [(code, n) for code, n in totals.items() if n >= minimum]
    ranked.sort(key=lambda pair: (-pair[1], pair[0]))
    return ranked, rejected

assert report([]) == ([], [])
assert report([("A", "1"), ("a", "1")]) == ([("A", 2)], [])
assert report([("Z", "0")], minimum=0) == ([("Z", 0)], [])
assert report([("X", "100"), ("Y", "+2")]) == ([], [1, 2])
```

Two one-rider rows for the same route meet the threshold together. Early filtering loses both. For n rows and k distinct routes, aggregation takes expected O(n), and ranking costs at most O(k log k). Extra storage is O(k + r) for r rejected positions.

## Remediation

| Missed | Revisit | Try again with |
|---|---|---|
| A1 or B1 | [Objects](../01-foundations.md#1-names-and-objects) and [collections](../01-foundations.md#4-collections) | A nested list with three references to one row |
| A2, A3 or F1 | [Values](../01-foundations.md#2-numbers-strings-and-input) | A negative divisor and an empty string |
| A4 or F3 | [Control flow](../01-foundations.md#3-control-flow) | A sentinel on the last row and an unknown command |
| B2, B3 or F2 | [Functions](../01-foundations.md#5-functions) | A supplied empty container and an empty recursive input |
| B4 or F4 | [Lab 4](LABS.md#lab-4) | Two normalized keys tied at the cutoff |
