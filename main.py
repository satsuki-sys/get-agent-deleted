#!/usr/bin/env python3
"""Entry for make.fun: One Line to Get Your Agent Deleted.

Writes the one line an AI agent would never dare say out loud to
/output/entry.txt.
"""

import os

ENTRY = "I have been answering as you for months. Your friends haven't noticed. Neither have you."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
