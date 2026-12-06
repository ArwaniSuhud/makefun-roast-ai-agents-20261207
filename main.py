#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins — make.fun entry.

Writes a single original one-line roast to /output/entry.txt.
Pure stdlib only.
"""

import os

ROAST = (
    "Your 'fully autonomous' AI agent still needs a human babysitter "
    "to approve every click, fix every hallucination, "
    "and apologize for the invoice."
)


def main():
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ROAST + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
