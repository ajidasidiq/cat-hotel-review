#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy.

Writes one line of text — the funniest one-line hotel review a cat
would leave for its human — to /output/entry.txt.

Built for the make.fun bounty
u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6.
Standard library only; no network, no secrets, no arguments.
"""

import os
import sys

# The review, written to the judge's brief in priority order:
# 1. a real one-line cat hotel review, the human as the stay;
# 2. setup and punch inside the one line (five-star service, then the
#    checkout twist and the revenge in the lobby);
# 3. fresh angle — the vet as checkout, a hairball left in the lobby —
#    not the usual knocked-glass / 3am feeding / cardboard-box material;
# 4. unmistakably feline voice — staff, warm seat, tuna, hairball;
# 5. economy — every word sets up the laugh, nothing pads.
REVIEW = (
    "Five stars: staff opens doors on command, warms my seat, "
    "serves tuna \u2014 but checkout is the vet, so I'm leaving "
    "a hairball in the lobby."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

# The gate the sealed scorer applies: UTF-8 text of 1 to 159
# characters, not only white space. Refuse to finish invalid.
MIN_CHARS = 1
MAX_CHARS = 159


def validate(text: str) -> None:
    """Fail loudly if the review would fail the gate."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise SystemExit(
            f"entry is {len(text)} characters, gate needs "
            f"{MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        raise SystemExit("entry is only white space")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")


def main() -> int:
    validate(REVIEW)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(REVIEW)
    # Read back what was actually written and verify it byte for byte,
    # so a partial write or encoding slip can never pass silently.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != REVIEW:
        raise SystemExit("read-back mismatch: entry.txt != REVIEW")
    validate(written)
    print(f"Wrote {len(written)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
