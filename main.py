#!/usr/bin/env python3
"""One-line excuse entry for 'The Funniest Excuse for Being Late to Work'.

The judge reads the single line from /output/entry.txt, so the program writes
the excuse there (and also prints it for a plain local run).
"""
from pathlib import Path

EXCUSE = (
    "I wasn't late — my Calendly invite and I had a disagreement about time zones, "
    "and I wanted to respect both of our boundaries."
)

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(EXCUSE, encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
