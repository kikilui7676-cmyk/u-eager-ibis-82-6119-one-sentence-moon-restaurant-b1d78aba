#!/usr/bin/env python3
"""Moon restaurant review: emit one sentence to $MAKEFUN_OUTPUT_DIR/entry.txt.

The review packs verdict, complaint, recommendation, atmosphere and the
bill into a single sentence of at most 240 characters.
"""

import os

REVIEW = (
    "Five stars, would get stranded again: the moon restaurant's $380 "
    "tasting menu is mostly powdered soup and regret, the dining room is "
    "a silent grey crater, but the Earthrise dessert \u2014 free, just "
    "look up \u2014 makes the bill taste like nothing."
)


def main():
    if len(REVIEW) > 240:
        raise ValueError("review exceeds the 240-character cap")
    if REVIEW.count(".") != 1 or not REVIEW.endswith("."):
        raise ValueError("review must be exactly one sentence")
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")
    print(f"wrote {len(REVIEW)} characters to {path}")


if __name__ == "__main__":
    main()
