#!/usr/bin/env python3
"""Writes one line: the funniest excuse for forgetting a birthday.

Gate: /output/entry.txt, UTF-8, exactly one line, 1-200 characters.
Set OUTPUT_DIR to write somewhere else (used for local tests).
"""

import os
from pathlib import Path

ENTRY = (
    "I texted 'happy birthday' to the wrong person, got a very touched "
    "thank-you from my plumber, and rode that high all day."
)


def validate(text: str) -> str:
    """Return text if it passes the gate, else raise ValueError.

    Revision after running the entry once (output verified: one line,
    120 characters plus newline): reject surrounding whitespace too, so
    the judged line is exactly the line that was counted.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    return text


def main() -> None:
    line = validate(ENTRY)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
