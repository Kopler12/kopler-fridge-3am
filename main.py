#!/usr/bin/env python3
"""The Fridge Texts at 3AM — one line, texted by a fridge that has seen enough.

Writes the entry to /output/entry.txt for the make.fun gate
(UTF-8, 1-160 characters, a single line).
"""

import os

ENTRY = (
    "u up? fourth time tonight. i'm a fridge, not a slot machine "
    "— the cheese is not about to jackpot."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    # Cold light, warm leftovers: keep the midnight nudge short enough to read half-asleep.
    assert ENTRY == ENTRY.strip(), "no stray padding around the 3am text"
    assert len(ENTRY.split()) >= 8, "too terse to sound like a fed-up appliance"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
