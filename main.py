#!/usr/bin/env python3
"""Entry generator: The Product Photo Prompt Formula.

This contest wants a reusable formula for AI product photos,
not a joke.  The entry therefore has two parts: a fill-in
template with bracketed slots (product, background, lighting,
angle, lens, style, plus a negative prompt), and one worked
example -- a sage ceramic mug -- showing every slot filled.
A seller can copy the formula, swap the slots, and get a
consistent catalog look across listings.

The character budget is 780 and the entry is 636, leaving
headroom rather than cramming.  The newline between formula
and example is part of the entry, so validation here checks
for both sections instead of forbidding newlines outright.

Output goes to /output/entry.txt, or $MAKEFUN_OUTPUT_DIR.
"""

import os
import sys
from pathlib import Path

MAX_LENGTH = 780

# Slot order mirrors how a photographer would set up the shot:
# subject, backdrop, lights, camera position, lens, grade.
# The negative list targets the classic AI failure modes --
# glare, blur, warped logos, stray props, watermarks.
FORMULA = (
    "FORMULA: Studio product photo of [product+material+color], "
    "centered on [background: seamless color/surface], "
    "[lighting: softbox left + fill right], "
    "[angle: 45-degree/eye-level/flat-lay], [lens: 85mm, f/8], "
    "[style: minimal premium], sharp label, true color, "
    "soft shadow, no props. Negative: glare, blur, warped logo, "
    "extra objects, watermark."
)

EXAMPLE = (
    "EXAMPLE: Studio product photo of a matte sage ceramic mug, "
    "centered on seamless warm-white background, "
    "softbox left + fill right, 45-degree angle, 85mm, f/8, "
    "minimal premium, sharp glaze texture, true color, "
    "soft shadow, no props. Negative: glare, blur, warped handle, "
    "extra objects, watermark."
)

ENTRY_STRING = FORMULA + "\n" + EXAMPLE


def validate(entry: str) -> None:
    """Both sections must survive any future edit."""
    if not entry.strip():
        raise ValueError("entry is blank")
    if len(entry) > MAX_LENGTH:
        raise ValueError(
            f"entry is {len(entry)} characters, limit is {MAX_LENGTH}"
        )
    if "FORMULA:" not in entry or "EXAMPLE:" not in entry:
        raise ValueError("entry needs both formula and example")


def output_directory() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def write_entry(entry: str, directory: Path) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(entry, encoding="utf-8")
    target.chmod(0o644)
    return target


def main() -> int:
    validate(ENTRY_STRING)
    target = write_entry(ENTRY_STRING, output_directory())
    print(f"Wrote {len(ENTRY_STRING)}/{MAX_LENGTH} characters to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
