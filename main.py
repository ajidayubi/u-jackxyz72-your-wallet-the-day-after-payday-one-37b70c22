#!/usr/bin/env python3
"""Write one honest wallet line to /output/entry.txt.

The competition gate wants UTF-8 text of 1 to 200 characters, and the
judge compares lines on humour, specificity and relatability in the
wallet's own voice. This line names the exact drains: rent, PayLater,
and a Rp50,000 share of a farewell gift for a coworker whose name the
owner never learned, leaving Rp8,000 the day after payday.
"""

import os

LINE = (
    "I was rich for six hours: rent took half, PayLater took the rest, "
    "and now I'm Rp8,000 after your Rp50,000 share of a farewell gift "
    "for a coworker whose name you never learned."
)


def main() -> None:
    # Self-check against the gate before writing: one line, 175 chars.
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
