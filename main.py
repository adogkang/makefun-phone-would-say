#!/usr/bin/env python3
"""Entry for make.fun bounty: The Funniest Thing Your Phone Would Say.

Writes one line, in the phone's own voice, to /output/entry.txt.
"""

import os

LINE = "You charge me to 100%, drain me to 3% watching videos of newer phones, then whisper 'why are you dying?' - I'm not dying. I'm leaving you."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
