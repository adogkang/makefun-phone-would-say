#!/usr/bin/env python3
"""Entry for make.fun bounty: The Funniest Thing Your Phone Would Say.

Writes one line, in the phone's own voice, to /output/entry.txt.
"""

import os

# Replacement entry for the later rounds, built jointly: the phone
# confesses it fakes dying at 1% - battery voice, one clear idea, and
# the turn (it is protecting the owner, not failing) lands at the end.
CONFESSION = "I don't actually die at 1% at 2 AM\u2014"
TURN = "I just fake passing out so you'll finally go to sleep."
LINE = CONFESSION + TURN


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        # No writable /output (e.g. a local run): stdout still carries it.
        pass
    print(LINE)


if __name__ == "__main__":
    main()
