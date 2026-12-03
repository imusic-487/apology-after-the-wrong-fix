#!/usr/bin/env python3
"""Write the apology entry to /output/entry.txt.

Deterministic: the entry is a fixed string, so every run writes the
same bytes. Python 3.13 standard library only.
"""

import os

ENTRY = "Sorry \u2014 I was so sure I'd fixed your bug that I'd already congratulated myself for fixing the wrong one."


def get_entry():
    """Return the one-line apology to submit."""
    return ENTRY


def write_entry(path="/output/entry.txt"):
    """Write the entry to path, creating its directory if needed."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(get_entry())


def main():
    write_entry()


if __name__ == "__main__":
    main()
