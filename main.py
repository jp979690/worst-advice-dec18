#!/usr/bin/env python3
"""One line: the worst advice ever actually followed, and what it cost.

Three beats in one breath: the advice, the fan club it earned the
slides, the boss's questions, and the nickname that cannot be returned.
"""
import os

TEXT = (
    "'Just wing the presentation' - I did, and now my slides have a fan club, "
    "my boss has questions, and I have a nickname I cannot return."
)

# The gate counts the trailing newline, so keep one character spare.
assert len(TEXT) + 1 <= 140
assert "\n" not in TEXT


def main():
    # The harness reads exactly one file, so write exactly one line.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
