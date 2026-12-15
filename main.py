"""Writes the inspired-by perfume recipe for the make.fun bounty."""

import os
from pathlib import Path

# The entry: public notes only, every ingredient weighed in grams.
ENTRY = (
    "Fresh fruity version, inspired by La Vie Est Belle's public notes, 30 g batch: perfumer's alcohol 24.2 g; "
    "blackcurrant 0.9 g, pear 0.9 g; iris 0.9 g, jasmine 0.7 g, orange blossom 0.7 g; "
    "praline 0.9 g, vanilla 0.5 g, patchouli 0.15 g, tonka bean 0.15 g. "
    "Weigh base and heart oils first, add the top notes, then pour in the alcohol slowly while swirling; seal the bottle. "
    "Macerate 10 to 14 days in a dark place, shaking daily the first week, then strain through a coffee filter "
    "into a spray bottle. Patch test one drop on the inner forearm, wait 24 hours, and skip it entirely "
    "if irritation shows; keep away from eyes and flames."
)

assert 1 <= len(ENTRY) <= 800, len(ENTRY)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
