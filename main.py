#!/usr/bin/env python3
"""Write one campfire-around-the-router sentence to /output/entry.txt.

The whole entry is that single line: no extra prose, no trailing
commentary, just the sentence followed by one newline.
"""

import os

LINE = (
    "When the Wi-Fi dies, we'll gather around the router like a campfire "
    "and take turns guessing what the internet is doing without us."
)


def main():
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 240
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
