#!/usr/bin/env python3
"""Fortune in One Breath — writes one single-sentence fortune to
$MAKEFUN_OUTPUT_DIR/entry.txt.

The fortune: creation outlasts consumption. What you scroll past tonight
will not remember you; what you make will. It speaks to a life of screens
without scolding, and the turn lands in the last few words.
"""

import os
from pathlib import Path

ENTRY = "What you scroll past tonight will not remember you; what you make will."


def main() -> None:
    # Self-validate the sealed gate before writing: 1-80 chars, not only
    # whitespace, a single sentence, no leading/trailing whitespace and
    # no trailing newline (the file is written exactly as ENTRY).
    if not 1 <= len(ENTRY) <= 80:
        raise SystemExit(f"entry is {len(ENTRY)} chars, gate is 1-80")
    if not ENTRY.strip():
        raise SystemExit("entry is only whitespace")
    if ENTRY != ENTRY.strip():
        raise SystemExit("entry has leading or trailing whitespace")
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    # Round-trip verification: read the file back and confirm it matches
    # byte for byte, so the grader's two runs are deterministic.
    back = target.read_text(encoding="utf-8")
    if back != ENTRY:
        raise SystemExit("round-trip mismatch: written file differs from ENTRY")
    print(f"wrote {len(ENTRY)} chars to {target}: {ENTRY}")


if __name__ == "__main__":
    main()
