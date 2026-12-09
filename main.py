#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late - a one-line entry for the
make.fun bounty u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b.

Writes the AI assistant's funniest excuse for being late to work (a single
line, at most 140 characters) to /output/entry.txt, exactly the same bytes
on every run.
"""

import os

LINE = (
    "Sorry I'm late \u2014 I asked myself for the fastest route, believed me "
    "completely, and spent the morning being confidently wrong at scale."
)


def write_entry() -> str:
    """Write LINE to the entry file and return the path used."""
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    return path


def main() -> None:
    assert 1 <= len(LINE) <= 140, "entry must be 1 to 140 characters"
    write_entry()


if __name__ == "__main__":
    main()
