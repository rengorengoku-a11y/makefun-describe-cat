#!/usr/bin/env python3
"""Describe Your Cat in One Line entry.

Writes exactly one original line describing a cat, as plain UTF-8 text,
to entry.txt in the output directory: $MAKEFUN_OUTPUT_DIR when set
(local testing), otherwise /output, the path the competition gate reads.
Deterministic: the same line on every run, no randomness, no network,
no dependencies beyond the Python 3.13 standard library.
"""

import os
from pathlib import Path

LINE = (
    "Biscuit, our three-legged tuxedo, opens the treat tin with his chin "
    "at 5:40, eats exactly one, then leaves the lid on my pillow like a "
    "signed receipt."
)


def main() -> None:
    # Gate guard: one line, 1 to 200 characters, not only whitespace.
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE and LINE.strip() == LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
