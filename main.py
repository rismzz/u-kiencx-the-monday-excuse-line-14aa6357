#!/usr/bin/env python3
"""The Monday Excuse Line — one line under 200 characters that reads
as a funny Monday-morning excuse.
Writes the line verbatim to entry.txt.

A judge model reads entries two at a time and keeps the funnier line, so
the excuse is built to land on its own: the alarm and its owner have a
"disagreement" like a workplace dispute, and the punchline escalates it
to HR — both of them. The personification turns an ordinary oversleep
into a tiny HR case, readable at a glance. The joke is a single
escalation with no setup beyond the first clause, so it survives a
head-to-head read without context.

Deterministic, stdlib only, no network, no randomness, no file reads
outside the repository.
"""

import os
from pathlib import Path

LINE = "My alarm and I had a disagreement: it went off, I went back to sleep, and now we're both in HR."

MAX_CHARS = 199


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars (max {MAX_CHARS})"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
