#!/usr/bin/env python3
"""One Line, One Whole Story -- make.fun entry.

Writes a single line holding a complete tiny story to /output/entry.txt:

  - a character: Mara, and her thirty-year morning ritual;
  - a turn: the funeral turns two cups into one;
  - an ending that lands: she finally drinks her own cup, reframing
    every morning that came before it.

The program is deterministic: it writes the same line on every run.
"""

from pathlib import Path

LINE = (
    "Every morning for thirty years, Mara set out two cups before her own; "
    "the morning after the funeral, she set out one, "
    "and finally drank it herself."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    text = LINE.strip()
    if not text or text.isspace():
        raise ValueError("line must not be blank")
    if not 1 <= len(text) <= 240:
        raise ValueError(f"line must be 1-240 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    if OUTPUT_PATH.read_text(encoding="utf-8") != text:
        raise ValueError("round-trip mismatch writing entry")
    print(text)


if __name__ == "__main__":
    main()
