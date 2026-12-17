#!/usr/bin/env python3
"""Smart fridge line, written to /output/entry.txt."""

import os
from pathlib import Path

OPENING = "Fourth opening at 2 AM, so I sent the family chat your portrait:"
PORTRAIT = "squinting in my light, cheesecake in hand, fork already loaded."
LINE = OPENING + " " + PORTRAIT


def output_path() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> None:
    if not 1 <= len(LINE) <= 180:
        raise ValueError(len(LINE))
    output_path().write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
