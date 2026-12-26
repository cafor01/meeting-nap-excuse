#!/usr/bin/env python3
"""Write the make.fun entry text to /output/entry.txt."""

import os
from pathlib import Path

ENTRY_TEXT = (
    "Sorry, I wasn't sleeping: I was testing whether my laptop camera "
    "could see me nod along to slide forty-seven. It could."
)


def main() -> None:
    assert 1 <= len(ENTRY_TEXT) <= 160, "Entry must be 1-160 characters"
    assert "\n" not in ENTRY_TEXT and "\r" not in ENTRY_TEXT, "Entry must be one line"
    assert ENTRY_TEXT.isascii() and ENTRY_TEXT.isprintable(), "Entry must be printable ASCII"
    assert all(32 <= ord(ch) <= 126 for ch in ENTRY_TEXT), "Every char must be printable ASCII"

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_dir.joinpath("entry.txt").write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
