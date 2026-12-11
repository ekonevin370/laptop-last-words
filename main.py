#!/usr/bin/env python3
"""The Funniest One-Line Thing Your Laptop Said Before Dying.

Writes a single original line (1-120 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default: /output/entry.txt).
"""

import os
from pathlib import Path

ENTRY = "Tell the charger— no. Tell Chrome it finally won."


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 120, f"entry must be 1-120 characters, got {len(ENTRY)}"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
