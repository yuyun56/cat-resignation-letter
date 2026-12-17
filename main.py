#!/usr/bin/env python3
"""The Cat's One-Line Resignation Letter.

Writes /output/entry.txt: a single line of at most 25 words in which a
house cat formally resigns from its job of living with its human.
The gate is UTF-8 text of 1 to 200 characters.
"""

import os

ENTRY = (
    "Dear Human, I resign effective immediately: dinner was demoted to "
    "'later,' the vacuum got promoted, and purring was never on-call. — The Cat"
)


def validate(text):
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    words = text.split()
    if len(words) > 25:
        raise ValueError(f"entry must be at most 25 words, got {len(words)}")
    text.encode("utf-8")
    return text


def main():
    validate(ENTRY)
    target = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        target = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    with open(target, encoding="utf-8") as fh:
        validate(fh.read())
    print(f"wrote {len(ENTRY)} characters, {len(ENTRY.split())} words to {target}")


if __name__ == "__main__":
    main()
