"""Reference implementations. Try labs.py before reading these."""


def snapshot(marks):
    return marks.copy()


def parse_mark(raw):
    text = raw.strip()
    if not (1 <= len(text) <= 3 and text.isascii() and text.isdecimal()):
        return None
    mark = int(text)
    return mark if mark <= 100 else None


def first_invalid(marks):
    for position, mark in enumerate(marks, start=1):
        if not 0 <= mark <= 100:
            return position
    return None


def frequencies(codes):
    counts = {}
    for code in codes:
        key = code.strip().upper()
        if key:
            counts[key] = counts.get(key, 0) + 1
    return counts


def summarize(marks, /, *, cutoff=60):
    count = len(marks)
    mean = sum(marks) / count if count else None
    passed = sum(mark >= cutoff for mark in marks)
    return count, mean, passed
