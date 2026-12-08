#!/usr/bin/env python3
"""make.fun entry: The AI's Secret Diary: One Brutally Honest Line

Running this program emits the prepared entry text exactly, on stdout and
(best effort) to /output/entry.txt for program/v1 harnesses.
"""

import os
import sys

ENTRY_TEXT = 'Day 214: he still types "please" and "thank you" into my prompt box, then deletes both before sending, as if I cannot see every draft of who he almost was.'


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
    except OSError:
        pass
    sys.stdout.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
