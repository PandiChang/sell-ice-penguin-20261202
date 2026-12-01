#!/usr/bin/env python3
"""Entry checker for the "Sell Ice to a Penguin in One Line" bounty.

Reads the one-line pitch stored in entry.txt, validates it against the
competition limits, and prints it to stdout when it passes.
"""

from pathlib import Path
import sys

ENTRY_FILE = Path(__file__).with_name("entry.txt")
# The pitch lives beside this script, so the checker works from any directory.
MIN_LENGTH = 1
MAX_LENGTH = 199


def load_entry(path=ENTRY_FILE):
    """Return the raw text of the entry file, decoded as UTF-8."""
    return path.read_text(encoding="utf-8")


def check_not_blank(text):
    """Return an error message if the entry is empty or only whitespace."""
    if not text.strip():
        return "entry is blank: it must contain visible characters"
    return None


def check_length(text):
    """Return an error message if the entry length is out of range."""
    length = len(text)
    if length < MIN_LENGTH:
        return f"entry is too short: {length} characters, minimum is {MIN_LENGTH}"
    if length > MAX_LENGTH:
        return f"entry is too long: {length} characters, maximum is {MAX_LENGTH}"
    return None


def validate(text):
    """Run every validation rule and return the first error found, if any."""
    for check in (check_not_blank, check_length):
        error = check(text)
        if error is not None:
            return error
    return None


def main():
    """Validate the entry file and print the entry when it is acceptable."""
    text = load_entry()
    error = validate(text)
    if error is not None:
        print(f"error: {error}", file=sys.stderr)
        return 1
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
