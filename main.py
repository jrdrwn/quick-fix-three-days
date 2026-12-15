#!/usr/bin/env python3
"""Write the one-line status entry for make.fun."""

import os
import sys

LINE = (
    "Quick update! Fixed that +07:00 offset typo \u2705 It only took three days, "
    "a new date parser, 38 migrations, and deleting Tuesdays \u2014 but timestamps "
    "are correct now, assuming today is still today. Shipping!"
)


def main() -> None:
    if "--verify" in sys.argv[1:]:
        print(LINE)
        print(f"chars: {len(LINE)}")
        assert 1 <= len(LINE) <= 280, "line must be 1-280 characters"
        assert "\n" not in LINE and "\r" not in LINE, "line must be single-line"
        assert LINE.strip(), "line must not be only whitespace"
        print("verify: ok")
        return

    output_path = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
