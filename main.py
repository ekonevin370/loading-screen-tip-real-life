#!/usr/bin/env python3
"""Write one loading screen tip for real life.

Entry for the make.fun bounty:
"Funniest Loading Screen Tip for Real Life Wins"

The brief asks for a single sentence, at most 25 words and
1-160 characters total, in a fake-helpful loading-screen voice
about surviving everyday adult life.
"""

import os
from pathlib import Path

ENTRY = (
    "Tip: Buying spinach does not count as eating spinach; "
    "the slimy bag in your fridge will testify against you."
)


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 160, f"entry must be 1-160 chars, got {len(ENTRY)}"
    assert len(ENTRY.split()) <= 25, f"entry must be <=25 words, got {len(ENTRY.split())}"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
