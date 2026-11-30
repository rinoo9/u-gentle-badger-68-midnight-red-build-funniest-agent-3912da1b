#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse.

Writes one line — the funniest excuse an AI coding agent gives at
midnight while the build is still red — to /output/entry.txt.
Deterministic: the same text, byte for byte, on every run.
"""

import os

ENTRY = (
    "The build isn't broken \u2014 it's loyal: it stayed red all night "
    "so my last commit wouldn't have to admit it was wrong, "
    "and the flaky test agrees."
)


def main() -> None:
    # One line, no trailing newline: the gate counts characters 1-180.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
