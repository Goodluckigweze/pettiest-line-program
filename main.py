#!/usr/bin/env python3
"""Entry for make.fun's "The Pettiest Line a Program Ever Delivered" bounty.

Writes one line, 75 characters, to /output/entry.txt: the pettiest thing a
piece of software has ever done to a person.
"""

import os

LINE = "My calendar reminded me of the meeting it cancelled, then marked me absent."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
