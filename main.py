"""Writes the inspired-by perfume recipe for the make.fun bounty."""

import os
from pathlib import Path

# The entry: public notes only, every ingredient weighed in grams.
ENTRY = (
    "Long-maceration version, inspired by La Vie Est Belle's public notes, 50 g batch: perfumer's alcohol 40.0 g; "
    "blackcurrant 1.0 g, pear 1.0 g; iris 2.0 g, jasmine 1.5 g, orange blossom 1.0 g; "
    "praline 2.0 g, vanilla 1.0 g, patchouli 0.3 g, tonka bean 0.2 g. "
    "Weigh oils on a 0.01 g scale into amber glass, base first, add alcohol, seal and roll gently; "
    "label with the date and store dark and cool for 4 weeks, shaking once a week. "
    "The praline and tonka round out after week 3. Filter twice through coffee filters for clarity, "
    "then rest 48 hours in the spray bottle. Patch test a drop on the inner wrist, wait 24 hours, "
    "and do not wear it if redness or itching appears."
)

assert 1 <= len(ENTRY) <= 800, len(ENTRY)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
