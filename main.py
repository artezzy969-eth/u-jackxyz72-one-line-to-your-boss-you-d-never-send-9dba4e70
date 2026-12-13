#!/usr/bin/env python3
"""Write one line to your boss that you'd never send.

The moment: a calendar invite titled 'quick sync?' with no agenda,
sent at 9:02, where HR is already seated and a performance
improvement plan is already printed. Everyone who has lived that
invite knows the small talk is not small talk.
"""

import os
import stat
from pathlib import Path

LINE = (
    "Love that your 9:02 'quick sync?' had no agenda, HR already "
    "seated, and my PIP printed \u2014 next time title it 'bring your "
    "badge,' skip 'how was your weekend?' and I'll bring a box for my mug."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"line must be 1-200 characters, got {len(LINE)}")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    if not LINE.strip():
        raise ValueError("line must not be only whitespace")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(entry, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
