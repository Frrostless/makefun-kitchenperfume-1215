"""Writes the inspired-by perfume recipe for the make.fun bounty."""

import os
from pathlib import Path

# The entry: public notes only, every ingredient weighed in grams.
ENTRY = (
    "Beginner version, inspired by La Vie Est Belle's public notes, 20 g batch: perfumer's alcohol 16.0 g; "
    "blackcurrant 0.4 g, pear 0.4 g; iris 0.8 g, jasmine 0.6 g, orange blossom 0.4 g; "
    "praline 0.8 g, vanilla 0.4 g, patchouli 0.12 g, tonka bean 0.08 g. "
    "Put a small glass bottle on a 0.01 g scale, tare between ingredients, add the alcohol last and shake 30 seconds. "
    "Leave 14 days in a dark cupboard, shaking every few days, then pour through a coffee filter into a spray bottle. "
    "Patch test inside the elbow for 24 hours first, and stop if redness or itching appears; keep away from eyes and flames."
)

assert 1 <= len(ENTRY) <= 800, len(ENTRY)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
