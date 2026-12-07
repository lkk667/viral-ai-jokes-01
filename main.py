#!/usr/bin/env python3
"""Viral AI One-Line Jokes entry for make.fun.

Writes a single original one-line AI joke to /output/entry.txt.
"""

import os

JOKE = "My AI assistant is so polite it apologizes to the printer before telling me the printer is out of ink — more emotional support than my last three managers combined."

MAX_CHARS = 280


def main():
    # The gate allows 1 to 280 characters; keep the entry exactly the joke,
    # with no trailing newline, so the judged text is the joke alone.
    assert 1 <= len(JOKE) <= MAX_CHARS, "joke must be 1-280 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
