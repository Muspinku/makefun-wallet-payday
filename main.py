#!/usr/bin/env python3
"""Your Wallet the Day After Payday: One Honest Line.

Writes the single entry line to ``entry.txt`` inside the directory named
by the ``MAKEFUN_OUTPUT_DIR`` environment variable (default ``/output``).
The file is UTF-8 with no trailing newline. Standard library only.
"""

import os
import sys
import unicodedata

ENTRY = (
    "Yesterday payday made me fat; today I'm 63 cents, a receipt for "
    "Mom's heart pills and the motorbike installment, plus $41 you "
    "called 'just a loan' to Dimas — who blocked you by lunch."
)

MAX_LENGTH = 200


def validate(entry):
    """Return a list of problems with *entry*; an empty list means valid."""
    problems = []
    if not entry:
        problems.append("entry is empty")
        return problems
    if entry != entry.strip():
        problems.append("entry has leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        problems.append("entry is not a single line")
    if len(entry) > MAX_LENGTH:
        problems.append(
            "entry is %d characters; the limit is %d"
            % (len(entry), MAX_LENGTH)
        )
    for char in entry:
        if unicodedata.category(char) == "Cc":
            problems.append("entry contains a control character: %r" % char)
            break
    return problems


def main():
    problems = validate(ENTRY)
    if problems:
        for problem in problems:
            print("error: " + problem, file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, "entry.txt")
        with open(output_path, "w", encoding="utf-8", newline="") as handle:
            handle.write(ENTRY)
    except OSError as exc:
        print("error: could not write entry.txt: %s" % exc, file=sys.stderr)
        return 1

    print("Wrote %d characters to %s" % (len(ENTRY), output_path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
