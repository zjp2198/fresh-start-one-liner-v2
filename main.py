#!/usr/bin/env python3
"""Fresh-start advice, one line.

Writes a single sentence of advice for someone starting over to
/output/entry.txt. Gate: UTF-8 text, 1-120 characters, not only whitespace.
Standard library only; no network, no arguments.
"""

from pathlib import Path

LINE = "Text one person you trust today and tell them you're starting over — don't begin alone."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    text = LINE
    if not text.strip() or not 1 <= len(text) <= 120:
        raise ValueError("entry text must be 1-120 code points, not only whitespace")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
