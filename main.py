#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes the Moon's one-line review of Earth to /output/entry.txt
(and to $MAKEFUN_OUTPUT_DIR/entry.txt when that is set), then
prints it. The gate wants UTF-8 text of 1 to 140 characters.
"""

import os

LINE = (
    "Four billion years I've pulled your tides twice a day. "
    "Twelve of you visited once, left footprints and 96 bags "
    "of trash, and never called."
)


def output_paths():
    paths = ["/output/entry.txt"]
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        paths.insert(0, os.path.join(out_dir, "entry.txt"))
    return paths


def main():
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, gate is 1-140"
    assert "\n" not in LINE, "the review is one line, no paragraphs"
    assert LINE.isascii(), "the brief asks for one line in English"
    written = []
    for path in output_paths():
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE)
            written.append(path)
        except OSError:
            continue
    assert written, "could not write entry.txt anywhere"
    with open(written[0], encoding="utf-8") as fh:
        assert fh.read() == LINE, "entry.txt read-back mismatch"
    print(LINE)


if __name__ == "__main__":
    main()
