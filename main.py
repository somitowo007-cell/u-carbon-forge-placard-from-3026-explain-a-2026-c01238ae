#!/usr/bin/env python3
# Placard from 3026: a museum wall card, engraved in one line.
# Checks the placard text against the 280-character gate and writes
# it out. No network, no clock, no randomness anywhere below. Handle with care.

from pathlib import Path
import os
import sys

PLACARD = (
    "Wall clock, c. 2026. A ritual disc that counted down to dinner. "
    "Owners consulted it twice daily and still arrived late, "
    "suggesting it measured hope, not time."
)
CEILING = 280


def inspect(text):
    faults = []
    if len(text.strip()) == 0:
        faults.append("placard is empty")
    if len(text) > CEILING:
        faults.append("placard overflows the card")
    if "\r" in text or "\n" in text:
        faults.append("placard spans lines")
    return faults


def mount(text):
    destination = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text, encoding="utf-8", newline="")


def exhibit():
    faults = inspect(PLACARD)
    if faults:
        for fault in faults:
            print("placard fault:", fault, file=sys.stderr)
        return 1
    mount(PLACARD)
    return 0


if __name__ == "__main__":
    sys.exit(exhibit())
