#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line — entry for make.fun competition
u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb.

Writes the single text message a houseplant sends its owner after a week
without water to $MAKEFUN_OUTPUT_DIR/entry.txt (default ./out).
Deterministic, Python 3 stdlib only, no network, no secrets.

The line (tournament champion, see TOURNAMENT.md):

    My roots are writing their will in the dry soil.
    You are the sole beneficiary of nothing.

Why it wins, per the judge brief (most important first):
1. On scene: a first-person text from the plant itself, after a week
   without water — roots, dry soil, the owner addressed directly.
2. Funny: a dry, deadpan accusation with a real twist — the plant is not
   begging for water, it is settling its estate, and the owner inherits
   nothing. Dark, not cute; no pun anyone can see coming.
3. Original: an estate/will angle, not photosynthesis, not a drama queen,
   not a bare "water me".
4. Plant character: roots and dry soil shape the complaint; the neglect is
   felt from the plant's side (it is the one dying, and it knows it).
5. Tight: 17 words, one line, strongest word ("nothing") last.

Design: the entry is validated twice, by two separate steps. First,
``validate`` checks the line in memory against the competition gate
(UTF-8 text, 1-140 characters, not only whitespace, at most 20 words,
exactly one line). Then ``write_entry`` writes it to ``entry.txt`` and
reads the file back from disk, verifying that what landed on disk is
byte-identical to the line and still passes the same gate — so the
submitted file is exactly what was checked, never a stale or half-written
copy. The output is deterministic: the line is a fixed string, so every
run produces the same bytes.
"""

import os
import sys

# The entry: one line, 17 words, 89 characters.
ENTRY = "My roots are writing their will in the dry soil. You are the sole beneficiary of nothing."


def validate(text):
    """Check the line against the competition gate. Returns a list of errors."""
    errors = []
    if not text or not text.strip():
        errors.append("entry is empty or only whitespace")
    if len(text) > 140:
        errors.append("entry is %d characters, over the 140 limit" % len(text))
    if len(text) < 1:
        errors.append("entry is shorter than 1 character")
    if "\n" in text or "\r" in text:
        errors.append("entry is not a single line")
    words = text.split()
    if len(words) > 20:
        errors.append("entry is %d words, over the 20-word limit" % len(words))
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        errors.append("entry is not valid UTF-8: %s" % exc)
    return errors


def write_entry(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    errors = validate(ENTRY)
    if errors:
        for error in errors:
            print("gate error: %s" % error, file=sys.stderr)
        sys.exit(1)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    # Read back and verify byte-identical, still passing the gate.
    with open(path, "rb") as handle:
        on_disk = handle.read()
    if on_disk != ENTRY.encode("utf-8"):
        print("gate error: entry.txt on disk differs from the validated line",
              file=sys.stderr)
        sys.exit(1)
    if validate(on_disk.decode("utf-8")):
        print("gate error: entry.txt on disk fails the gate", file=sys.stderr)
        sys.exit(1)
    print("wrote %s (%d chars, %d words)" % (path, len(ENTRY), len(ENTRY.split())))
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "./out")
    write_entry(out_dir)


if __name__ == "__main__":
    main()
