#!/usr/bin/env python3
"""One-sentence moon restaurant review.

The review is built from short fragments and joined in code, so the
single sentence reads as one breath: a five-star verdict, the $380
tasting menu of powdered soup and regret, and the free Earthrise
dessert that makes the bill taste like nothing. The competition caps
the entry at 200 characters, so the grey-crater dining room line
from the first draft had to go; the dessert punchline stays.
"""

import os
import sys


def build_review() -> str:
    opener = "Five stars, would get stranded again: "
    menu = "the moon restaurant's $380 tasting menu is mostly "
    food = "powdered soup and regret, but the Earthrise dessert, "
    closer = "free, just look up, makes the bill taste like nothing."
    return opener + menu + food + closer


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    review = build_review()
    # Hard cap: the entry doubles as the submission title (max 200 chars).
    assert len(review) <= 200, f"review is {len(review)} chars, cap is 200"
    assert not review.endswith("\n"), "no trailing newline"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(review)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
