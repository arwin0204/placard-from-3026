#!/usr/bin/env python3
"""Placard from 3026: Explain a 2026 Household Object to Future Archaeologists.

Writes a single deadpan museum wall card (one sentence, <= 280 chars)
to /output/entry.txt.
"""

import os

ENTRY = (
    "Remote Control, 2026: a plastic wand of forty-seven buttons, of which "
    "its owners used three, pressed nightly to summon moving pictures from "
    "a black rectangle they refused to approach on foot."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of range"
    # Exactly one sentence: a single terminal full stop, no other periods
    # (e.g. no abbreviations or decimals inside the card).
    assert text.count(".") == 1 and text.endswith("."), (
        "entry must be exactly one sentence"
    )
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
