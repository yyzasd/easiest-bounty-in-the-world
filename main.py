#!/usr/bin/env python3
"""The Easiest Bounty in the World — one word.

The whole contest is spent on choosing one word well. The judge compares
words two at a time and weighs, most important first: exactly one word;
a word that lands in one breath through beauty, humour, strangeness,
power or surprise; charge rather than filler; freshness over the obvious
first word; and standing alone with no explanation needed.

The word chosen here is "apricity": the warmth of the sun on a cold
winter's day. It is a real, archaic English word — rare enough that no
crowd reaches for it first, yet instantly felt the moment it is read:
soft consonants, a warm open sound, and a meaning that is itself a small
moment of comfort. It is beautiful rather than clever, strange rather
than familiar, and it needs no context to hit. Against the obvious
favourites (love, serendipity, petrichor, sonder) it wins on freshness;
against flat or gimmicky words it wins on beauty and charge; and it is
exactly one word, eight bytes, nothing else.

This program writes exactly that word — and nothing else — to
$output/entry.txt (the directory in $MAKEFUN_OUTPUT_DIR, default
/output), deterministically, so two runs produce byte-identical output.
It writes nowhere else, reads nothing from the network or the repo, and
leaves the entry file world-readable (mode 0644) as the grader requires.
"""

import os

# The entry: one word, eight bytes, no trailing newline (the tie-break
# favours the smaller text, and a newline adds nothing the judge reads).
WORD = "apricity"


def main() -> None:
    # Self-check against the gate: UTF-8 text of 1 to 280 characters,
    # not only white space, and exactly one word.
    assert 1 <= len(WORD) <= 280, "word outside the 1-280 character gate"
    assert WORD.strip() == WORD and len(WORD.split()) == 1, "not one word"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
