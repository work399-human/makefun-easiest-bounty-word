#!/usr/bin/env python3
"""The Easiest Bounty in the World — make.fun entry.

Writes exactly one word to /output/entry.txt: the single most
beautiful, strange and powerful word — the smell of rain on dry earth.

Python 3 standard library only. No input, no network, no clock,
no randomness: every run writes the exact same bytes.
"""

import os
import sys

OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_ENV_VAR = "MAKEFUN_OUTPUT_DIR"

MIN_LENGTH = 1
MAX_LENGTH = 200

WORD = "Petrichor"


def output_path():
    """Where the word goes: $MAKEFUN_OUTPUT_DIR, else /output."""
    directory = os.environ.get(OUTPUT_ENV_VAR, DEFAULT_OUTPUT_DIR)
    return os.path.join(directory, OUTPUT_FILENAME)


def validate_word(word):
    """Gate: the entry must be exactly one word, 1-200 chars."""
    if not isinstance(word, str):
        raise ValueError("word must be a string")
    word.encode("utf-8")  # raises UnicodeEncodeError if not encodable
    if not word.strip():
        raise ValueError("word must not be empty or only whitespace")
    if len(word.split()) != 1:
        raise ValueError("entry must be exactly one word, got %r" % word)
    if not MIN_LENGTH <= len(word) <= MAX_LENGTH:
        raise ValueError(
            "word must be %d-%d characters, got %d"
            % (MIN_LENGTH, MAX_LENGTH, len(word))
        )
    return word


def write_entry(path, word):
    """Write the single word to path, no trailing newline."""
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(word)


def verify_entry(path, expected):
    """Read the file back and check it holds exactly the word we wrote."""
    with open(path, "rb") as handle:
        raw = handle.read()
    actual = raw.decode("utf-8")
    if actual != expected:
        raise ValueError(
            "read-back mismatch: wrote %d chars, read back %d chars"
            % (len(expected), len(actual))
        )
    return len(raw)


def main():
    path = output_path()
    validate_word(WORD)
    write_entry(path, WORD)
    size = verify_entry(path, WORD)
    print("wrote %s (%d characters, %d bytes)" % (path, len(WORD), size))
    return 0


if __name__ == "__main__":
    sys.exit(main())
