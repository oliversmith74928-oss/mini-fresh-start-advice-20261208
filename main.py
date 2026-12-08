#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over to
/output/entry.txt. Python 3.13 standard library only, no network,
fully deterministic: the same line, byte for byte, on every run.
"""

import os

ENTRY = (
    "Each morning, keep one small promise to yourself, "
    "and let that single kept word prove the new start is real."
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    text = ENTRY.strip()
    assert 1 <= len(text) <= 120, "entry must be 1-120 characters"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
