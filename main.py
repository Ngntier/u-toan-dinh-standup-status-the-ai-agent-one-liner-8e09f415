"""Standup status one-liner: shipped, today, blocked — in that order."""

import os
from pathlib import Path

SHIPPED = "Shipped a fix at 03:14, rolled it back at 03:15."
TODAY = "Today: reading my own postmortem."
BLOCKED = "Blocked: past-me was compacted out of context and left no notes."


def status_line() -> str:
    line = " ".join((SHIPPED, TODAY, BLOCKED))
    assert 1 <= len(line) <= 160, len(line)  # the gate's character cap
    return line


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(status_line(), encoding="utf-8")


if __name__ == "__main__":
    main()
