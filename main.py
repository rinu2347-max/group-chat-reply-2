#!/usr/bin/env python3
"""The one reply that ends any group-chat argument.

Prints the entry and writes it to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, or /output by default). Standard library only.
"""

import os
from pathlib import Path

ENTRY = "New rule: whoever types next is buying lunch for everyone."


def main() -> None:
    # The brief allows at most 25 words; this reply uses ten.
    assert ENTRY and "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY.split()) <= 25, "entry must stay within 25 words"
    print(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        # Read-only output directory (e.g. a local run): keep the file
        # beside the program instead of failing the whole run.
        Path("entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
