#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You — make.fun bounty
u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af.

Writes one line of text, at most 120 characters, and nothing else, to
/output/entry.txt: the honest review a cat would give its human.

The line is written in the voice of a star-rating review: it lists the
grievances first — late food service, the laptop claimed as a heated
bed, the 3am zoomies treated as a crime — then lands the twist in the
verdict, docking stars yet admitting it would still nap here. It stays
past the can-opener / empty-bowl cliches by letting one concrete feline
detail — the heated laptop bed — do the work, and it keeps the whole
review to a single tight line.
"""

import os

# The cat's honest review of its human (112 characters, one line, ASCII).
REVIEW = (
    "Food's always late, the laptop's my heated bed, and my 3am "
    "zoomies are a crime. Two stars, would still nap here."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = REVIEW
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not (1 <= len(text) <= 120):
        raise SystemExit(f"entry is {len(text)} chars, must be 1-120")
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the file length is exactly the line length,
    # so the 120-character gate is measured on the line itself.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {OUTPUT_PATH}: {len(text)} chars")
    print(text)


if __name__ == "__main__":
    main()
