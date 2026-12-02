#!/usr/bin/env python3
"""make.fun entry: "Apakah semua air sama?"

Writes one Indonesian one-liner answering whether all water is the same,
and why, to /output/entry.txt. Standard library only.
"""

import os

# The line names three waters by taste — rain (sky), tap (chlorine),
# sea (salt) — then answers the question with one twist: the only thing
# they share is their colour in the glass.
LINE = (
    "Tidak: air hujan rasanya langit, air keran bau kaporit, "
    "air laut rasanya garam \u2014 yang sama cuma warnanya di gelas."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE.strip()
    # The competition gate: UTF-8 text, 1 to 140 characters, one line.
    if not text or "\n" in text or len(text) > 140:
        raise ValueError("entry must be a single line of 1-140 characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
