#!/usr/bin/env python3
"""Real-Life Patch Notes entry: one funny one-line patch note.

Standard library only. Writes the patch note to /output/entry.txt.
"""

import os

PATCH_NOTE = (
    "v2.4.1: fixed a bug where the brain replayed your most embarrassing "
    "moment from 2014 at 3 a.m., with no skip button and the volume stuck "
    "on max."
)


def main():
    # The gate requires 1 to 160 characters of UTF-8 text.
    assert 1 <= len(PATCH_NOTE) <= 160, len(PATCH_NOTE)
    assert PATCH_NOTE.strip() == PATCH_NOTE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(PATCH_NOTE)
    print(PATCH_NOTE)


if __name__ == "__main__":
    main()
