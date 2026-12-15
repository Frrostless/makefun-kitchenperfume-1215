"""Writes the inspired-by perfume recipe for the make.fun bounty."""

import os
from pathlib import Path

# The entry: public notes only, every ingredient weighed in grams.
ENTRY = (
    "Sweet praline version, inspired by La Vie Est Belle's public notes, 30 g batch: perfumer's alcohol 24.0 g; "
    "blackcurrant 0.5 g, pear 0.7 g; iris 0.9 g, jasmine 0.8 g, orange blossom 0.5 g; "
    "praline 1.6 g, vanilla 0.7 g, patchouli 0.15 g, tonka bean 0.15 g. "
    "Warm the praline bottle in your hands so it pours, weigh base oils first, then heart, then top, "
    "add alcohol and roll the bottle between palms for 2 minutes. Macerate 21 days dark and cool, "
    "shaking every 3 days, then chill 2 hours and filter through a coffee filter into a spray bottle. "
    "Patch test on the inner wrist and wait a full day before wearing; do not use on broken skin or near flames."
)

assert 1 <= len(ENTRY) <= 800, len(ENTRY)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
