#!/usr/bin/env python3
"""Kitchen Perfumery: an original inspired-by J'adore recipe.

Writes one short DIY perfume recipe to /output/entry.txt.
Stdlib only, deterministic, no network or model calls.
"""

import os

ENTRY = """Golden Kitchen Bouquet - inspired by J'adore's public notes, not its formula
One 10 ml spray bottle. You need 8 ml perfumer's alcohol and these fragrance oils, in drops:
Base: white musk 4, vanilla 3, cedarwood 2, blackberry 2.
Heart: jasmine 4, lily-of-the-valley 3, tuberose 2, freesia 2, rose 3, orchid 1, plum 1, violet 1.
Top: pear 3, melon 2, magnolia 2, peach 2, mandarin 2, bergamot 2.
Mix: Add the base oils to a clean glass bottle and swirl gently. Add the heart oils, swirl again, then add the top oils last so the bright fruit and citrus stay fresh. Pour in the alcohol, cap, and shake for 10 seconds.
Rest 14 days in a dark cupboard, shaking once a day; the white flowers soften into the vanilla-musk base while pear and bergamot keep the opening sunny.
Patch test: dab a little inside your elbow, wait 24 hours, and do not use it if skin itches, burns or reddens.
"""


REQUIRED_NOTES = (
    "pear", "melon", "magnolia", "peach", "mandarin", "bergamot",
    "jasmine", "lily-of-the-valley", "tuberose", "freesia", "rose",
    "orchid", "plum", "violet", "musk", "vanilla", "cedar", "blackberry",
)


def validate(text: str) -> None:
    """Fail loudly if the gate limit or any named public note is missed."""
    if not 1 <= len(text) <= 900 or not text.strip():
        raise ValueError(f"entry must be 1-900 non-blank chars, got {len(text)}")
    missing = [n for n in REQUIRED_NOTES if n not in text.lower()]
    if missing:
        raise ValueError(f"missing notes: {missing}")
    for required in ("Patch test", "14 days", "Base:", "Heart:", "Top:"):
        if required not in text:
            raise ValueError(f"missing section: {required}")


def main() -> None:
    text = ENTRY
    validate(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
