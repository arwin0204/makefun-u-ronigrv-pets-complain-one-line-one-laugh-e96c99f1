#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh (make.fun).

Writes a single one-line complaint, in a cat's voice, to /output/entry.txt.

The line: a cat's 3 a.m. zoomies, aimed squarely at its human's face and
alarm clock. Specific to one animal's day, no setup, no filler, and it
steers clear of the usual walks / dinner / vacuum angles. The joke lands
on the first read: the cat is not apologising for the 3 a.m. sprint, it
is grading the alarm clock's performance and finding it wanting.
"""

import os

LINE = (
    "I waited until 3 a.m. to sprint across your face "
    "because your alarm clearly wasn't suffering enough."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"line is {len(text)} chars, must be 1-140"
    assert text.strip(), "line must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
