"""Sort every Markdown table that has a Grade column, strongest grade first.

Order: CONFIRMED / VERIFIED / WIRED, then PARTLY CONFIRMED, LEAD, CONFLICTING / ECHO, THEORY, NOT CONFIRMED /
UNVERIFIED, SUPERSEDED, DEBUNKED / CUT, UNKNOWN, NOTHING FOUND, and empty grades last. A grade with a note
("CONFIRMED (object)", "DEBUNKED (as a triangulation)") sorts by its first word(s). Rows with the same grade keep their
order, so a table that is already sorted does not change. Numbered rows keep their numbers, so references such as
"claims/the-seal.md rows 5-7" stay valid.

Prints the files it changed (one per line), so a hook can stage exactly those.
Run:  python .github/scripts/sort_grades.py
"""

from __future__ import annotations

import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[2]
FOLDERS = ["mysteries", "claims", "theories", "trivia", "drafts"]
FILES = ["crosscheck.md"]
RANK = [  # (prefix, rank); longer prefixes first where they share a start
    ("PARTLY CONFIRMED", 1), ("PARTLY VERIFIED", 1), ("PARTLY", 1),
    ("NOT CONFIRMED", 5), ("NOTHING FOUND", 9),
    ("CONFIRMED", 0), ("VERIFIED", 0), ("WIRED", 0),
    ("LEAD", 2), ("CONFLICTING", 3), ("ECHO", 3), ("THEORY", 4),
    ("UNVERIFIED", 5), ("SUPERSEDED", 6), ("DEBUNKED", 7), ("CUT", 7), ("UNKNOWN", 8),
]


def rank(cell: str) -> int:
    g = re.sub(r"[*_`~]", "", cell).strip().upper()
    if not g:
        return 10
    for prefix, r in RANK:
        if g.startswith(prefix):
            return r
    return 9


def cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def sort_tables(text: str) -> str:
    lines = text.split("\n")
    out, i = [], 0
    while i < len(lines):
        line = lines[i]
        is_head = (line.lstrip().startswith("|") and i + 1 < len(lines)
                   and re.match(r"^\s*\|(\s*:?-{3,}:?\s*\|)+\s*$", lines[i + 1]))
        if not is_head:
            out.append(line)
            i += 1
            continue
        head = cells(line)
        col = next((k for k, h in enumerate(head) if h.strip("* ").lower() == "grade"), None)
        j = i + 2
        while j < len(lines) and lines[j].lstrip().startswith("|"):
            j += 1
        rows = lines[i + 2:j]
        if col is not None and len(rows) > 1:
            keyed = [(rank(cells(r)[col]) if col < len(cells(r)) else 10, n, r) for n, r in enumerate(rows)]
            rows = [r for _, _, r in sorted(keyed)]
        out += [line, lines[i + 1], *rows]
        i = j
    return "\n".join(out)


def main() -> None:
    paths = [p for f in FOLDERS if (ROOT / f).exists() for p in (ROOT / f).rglob("*.md")]
    paths += [ROOT / f for f in FILES if (ROOT / f).exists()]
    for p in sorted(paths):
        t = p.read_text(encoding="utf-8")
        s = sort_tables(t)
        if s != t:
            p.write_text(s, encoding="utf-8", newline="\n")
            print(p.relative_to(ROOT).as_posix())


if __name__ == "__main__":
    main()
