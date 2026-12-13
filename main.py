#!/usr/bin/env python3
"""Write a one-line Yelp review from a game character to /output/entry.txt."""

import os

REVIEW = (
    "\u2605\u2605\u2606\u2606\u2606 He spent three hours sculpting my "
    "cheekbones, named me xXShadowBladeXx, sealed me in a full-face helmet "
    "forever, and skips every cutscene where I speak. "
    "A masterpiece, stored in a bucket."
)


def main() -> None:
    assert 1 <= len(REVIEW) <= 199, len(REVIEW)
    assert "\n" not in REVIEW and "\r" not in REVIEW
    assert REVIEW.strip()
    assert "\u2605" in REVIEW and "\u2606" in REVIEW
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(REVIEW)


if __name__ == "__main__":
    main()
