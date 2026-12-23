#!/usr/bin/env python3
"""Write the one-line cheeseburger recipe entry to /output/entry.txt."""

import os

LINE = (
    "Toast a soft bun; sear a thin 50g beef patty, salt & pepper, 60s/side, "
    "melt American cheese on it, add pickles, diced onion, ketchup & mustard; cap, serve hot."
)


def main() -> None:
    # Gate: one UTF-8 line of 1-160 characters, not only whitespace.
    assert LINE.strip() and "\n" not in LINE
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    tmp = "/output/.entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.replace(tmp, "/output/entry.txt")


if __name__ == "__main__":
    main()
