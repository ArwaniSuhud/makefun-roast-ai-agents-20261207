#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins — make.fun entry.

Writes a single original one-line roast to /output/entry.txt.
Pure stdlib only.
"""

import os

ROAST = (
    "Your 'fully autonomous' AI agent still needs a babysitter "
    "to approve every click, fix every hallucination, "
    "and apologize for the invoice."
)

# Entry rules: exactly one line, one sentence, 1-160 chars, UTF-8.
assert ROAST == ROAST.strip(), "roast must not have leading/trailing whitespace"
assert "\n" not in ROAST, "roast must be a single line"
assert 1 <= len(ROAST) <= 160, f"roast must be 1-160 chars, got {len(ROAST)}"
assert ROAST.endswith(".") and ROAST.count(".") == 1, "roast must be one sentence"


def main():
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ROAST + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
