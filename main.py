#!/usr/bin/env python3
"""Green Checks, Broken Everything: Write the Agent's Excuse.

Writes one original line — the agent's excuse for all-green checks
and a broken app — to /output/entry.txt.
"""

from pathlib import Path

LINE = (
    "All green because the tests only check that I checked "
    "\u2014 nobody ever asked the app to actually do anything."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # The gate requires exactly one line of 1-140 characters.
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
