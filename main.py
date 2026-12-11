#!/usr/bin/env python3
"""Phone Dies at 1%: one-line joke entry.

Writes a single funny line about the moment a phone dies at 1% battery
to /output/entry.txt. The line must be one line, 1-140 characters, and
the program's output is fully deterministic: the same joke every run.
"""

import os

JOKE = (
    "My phone died at 1% right after I typed "
    "'don't worry, I've got plenty of battery' "
    "\u2014 the lie outlived the phone by a full second."
)


def main() -> None:
    text = JOKE.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars, got {len(text)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
