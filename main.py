#!/usr/bin/env python3
"""doorbell-five-star-review: write the one-line dog Yelp review to entry.txt.

The entry is a single line, written byte-exact (no trailing newline) so the
gate counts exactly the review and nothing else.
"""

import os

ENTRY = (
    "Five stars for the doorbell. It rings, I bark, and the humans run "
    "to the door like I trained them. I already left my own review "
    "on the rug."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
