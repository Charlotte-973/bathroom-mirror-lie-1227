#!/usr/bin/env python3
"""One Sentence: The Lie You Tell Yourself Every Morning.

Writes a single deterministic sentence (<= 240 characters) to
/output/entry.txt, or to $MAKEFUN_OUTPUT_DIR/entry.txt when set.
"""

import os

SENTENCE = (
    "I'm fine, just tired, I tell the bathroom mirror at 6:12, "
    "barefoot on the cold tile, practicing a normal face so nobody "
    "at work asks what's wrong before the coffee kicks in."
)

assert 1 <= len(SENTENCE) <= 240
assert SENTENCE.endswith(".") and SENTENCE.count(".") == 1


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
