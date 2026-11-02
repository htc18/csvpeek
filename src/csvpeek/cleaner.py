"""CSV cleaning helpers used by the csvpeek CLI."""

from __future__ import annotations

import csv
from typing import Iterable, Iterator, List, Sequence


def normalize_headers(headers: Sequence[str]) -> List[str]:
    """Lower-case header names, turn spaces/dashes into underscores, de-duplicate."""
    out: List[str] = []
    used = {}
    for i, raw in enumerate(headers, start=1):
        name = (raw or "").strip().lower().replace(" ", "_").replace("-", "_")
        if not name:
            name = "column_%d" % i
        base = name
        n = used.get(base, 0)
        used[base] = n + 1
        if n:
            name = "%s_%d" % (base, n + 1)
        out.append(name)
    return out


def drop_empty_rows(rows: Iterable[Sequence[str]]) -> Iterator[List[str]]:
    """Yield stripped rows, skipping rows where every cell is blank."""
    for row in rows:
        if any((cell or "").strip() for cell in row):
            yield [cell.strip() for cell in row]


def dedupe(rows: Iterable[Sequence[str]]) -> Iterator[List[str]]:
    """Yield rows once, preserving the first occurrence order."""
    seen = set()
    for row in rows:
        key = tuple(row)
        if key in seen:
            continue
        seen.add(key)
        yield list(row)


def clean_rows(rows: Sequence[Sequence[str]], header: bool = True) -> List[List[str]]:
    """Normalise a table: headers first, then strip, drop blanks and duplicates."""
    rows = list(rows)
    if not rows:
        return []
    if header:
        head = normalize_headers(rows[0])
        body = rows[1:]
    else:
        head = ["column_%d" % i for i in range(1, len(rows[0]) + 1)]
        body = rows
    return [head] + list(dedupe(drop_empty_rows(body)))


def format_table(rows: Sequence[Sequence[str]], max_width: int = 32) -> str:
    """Render rows as a simple left-aligned text table."""
    if not rows:
        return "(empty)"
    clipped = [[(str(c) if c is not None else "")[:max_width] for c in row] for row in rows]
    widths = [0] * max(len(r) for r in clipped)
    for row in clipped:
        for i, cell in enumerate(row):
            widths[i] = max(widths[i], len(cell))
    lines = []
    for row in clipped:
        lines.append("  ".join(cell.ljust(widths[i]) for i, cell in enumerate(row)).rstrip())
    return "\n".join(lines)


def read_csv(path: str, delimiter: str = ",") -> List[List[str]]:
    with open(path, "r", newline="", encoding="utf-8-sig") as fh:
        return list(csv.reader(fh, delimiter=delimiter))


def write_csv(path: str, rows: Sequence[Sequence[str]], delimiter: str = ",") -> None:
    with open(path, "w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh, delimiter=delimiter)
        writer.writerows(rows)
