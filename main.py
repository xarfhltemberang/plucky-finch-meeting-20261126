#!/usr/bin/env python3
"""Write the one-line entry for the make.fun bounty
"The Meeting That Should Have Been an Email".

The entry is a single joke about a meeting that should have been an
email, at most 200 characters, written to /output/entry.txt with no
trailing newline, exactly as the kit's gate requires. The joke's turn
lands on the last word: the email went full circle — screenshotted onto
a slide, read aloud for forty-five minutes, then emailed back to
everyone as the minutes — and nobody in the room noticed.
"""

import os

ENTRY = (
    "Forty-five minutes, twelve people, one slide: the email, "
    "screenshotted, read aloud, then emailed to everyone as the minutes."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
