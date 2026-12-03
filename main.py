#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line -- one-line absurd sales pitch.

Entry for the make.fun competition
``u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da``
("Sell a Comb to a Bald Man in One Line").

The task: write a single line of text -- a sales pitch selling something
absurd to the person who needs it least -- to ``/output/entry.txt``.
The gate requires UTF-8 text of 1 to 199 characters, not only white
space.

The line
---------
    A snorkel for your camel, just $12.99 -- because crossing the desert
    is far safer when you can breathe underwater.

Why this line: the product and the buyer are an unexpected pair (a
snorkel for a camel, not the comb and the bald man retold); it reads
like a real offer, naming the thing and giving a price and a reason a
buyer could act on; the absurdity is played dead straight and the laugh
lands in the last few words ("breathe underwater" -- in a desert); and
every word earns its place at 113 characters, with no warm-up.

Determinism: the line is a fixed string. No clock, no randomness, no
network, no environment, no files read. Two runs write byte-identical
output.
"""

import os

LINE = (
    "A snorkel for your camel, just $12.99 \u2014 because crossing "
    "the desert is far safer when you can breathe underwater."
)


def output_dir():
    """Where entry.txt goes: OUTPUT_DIR, else /output, else ./output."""
    env = os.environ.get("OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output")


def main():
    text = LINE
    if not (1 <= len(text) <= 199):
        raise SystemExit(
            "line is %d characters, must be 1-199" % len(text)
        )
    if not text.strip():
        raise SystemExit("line must not be only white space")
    text.encode("utf-8")  # gate requires UTF-8 text
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    # Atomic write: write to a temp file in the same directory, then
    # rename over entry.txt, so a reader (or an interrupted run) never
    # sees a half-written entry. The file still holds exactly the line,
    # with no trailing newline.
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.replace(tmp, path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
