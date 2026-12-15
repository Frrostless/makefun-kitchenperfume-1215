"""Writes the inspired-by perfume recipe for the make.fun bounty."""

import os
from pathlib import Path

# The entry: public notes only, every ingredient weighed in grams.
ENTRY = (
    "Inspired-by La Vie Est Belle, 30 g batch at 20% concentrate (6.0 g oils + 24.0 g perfumer's alcohol): "
    "top blackcurrant 0.6 g, pear 0.6 g; heart iris 1.2 g, jasmine 0.9 g, orange blossom 0.6 g; "
    "base praline 1.2 g, vanilla 0.6 g, patchouli 0.18 g, tonka bean 0.12 g. "
    "Weigh each oil on a 0.01 g scale into an amber glass bottle, base first, then heart, then top; "
    "add the alcohol, cap, and swirl 1 minute. Macerate 14 days in a dark cupboard, shaking gently every 2 days; "
    "the iris softens and the praline rounds out after day 10. Filter through a coffee filter into a spray bottle "
    "and rest 48 hours more before wearing. Patch test first: dab one drop inside the elbow, wait 24 hours, "
    "and do not use it if redness or itching appears; keep away from eyes and flames."
)

assert 1 <= len(ENTRY) <= 800, len(ENTRY)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
