#!/usr/bin/env python3
"""Smart fridge 2 AM group-chat line.

Writes the one-sentence line to entry.txt in $MAKEFUN_OUTPUT_DIR,
falling back to /output. Stdlib only, deterministic.
"""

import os
from pathlib import Path

LINE = (
    "Fourth opening at 2 AM, so I sent the family chat your portrait: "
    "squinting in my light, cheesecake in hand, fork already loaded."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
