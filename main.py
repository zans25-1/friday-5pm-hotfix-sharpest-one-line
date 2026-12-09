#!/usr/bin/env python3
"""Friday 5 PM hotfix: write the sharpest one-line commit message.

The program writes exactly one line -- the commit subject for a Friday
5 PM production hotfix -- to /output/entry.txt, deterministically: the
same bytes on every run.

The line, written for this entry:
    Revert Friday 5 PM deploy, checkout back up

Why this line: it names what broke (the Friday 5 PM deploy took checkout
down) and that it is fixed (reverted; checkout is back up) in eight hard
words. "Revert" is the git-native verb, so the subject sits naturally in
a real shared history, and the wit is the situation itself -- reverting a
Friday 5 PM deploy -- not a pun bolted on. No filler, no ticket noise,
no exclamation mark.
"""

import os

LINE = "Revert Friday 5 PM deploy, checkout back up"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
