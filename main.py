#!/usr/bin/env python3
"""Entry for 'The Word You'd Delete From the Dictionary'.

Writes exactly one word to /output/entry.txt: the word to erase forever.
The pick: "irregardless" -- a double negative pretending to be a word,
which "regardless" already says better. No explanation, no newline,
nothing added around it.
"""

import os

WORD = "irregardless"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
