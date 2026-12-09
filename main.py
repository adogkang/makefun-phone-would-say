#!/usr/bin/env python3
"""Entry for make.fun bounty: The Funniest Thing Your Phone Would Say.

Writes one line, in the phone's own voice, to /output/entry.txt.
"""

import os

# The joke in three beats: pampered charge, drained on videos of newer
# phones, then the owner blames the phone - and the phone quits.
SETUP = "You charge me to 100%, drain me to 3% watching videos of newer phones, "
ACCUSATION = "then whisper 'why are you dying?' - "
PUNCHLINE = "I'm not dying. I'm leaving you."
LINE = SETUP + ACCUSATION + PUNCHLINE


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
