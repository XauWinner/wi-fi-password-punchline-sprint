#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint entry.

Writes one punchline to /output/entry.txt.

Sealed gate: the output must be UTF-8 text, 1-140 characters long,
and not only whitespace. Anything outside that gate is rejected
before anything is written.

The entry is a single fixed constant, so every run is deterministic:
no randomness, no clock, no network, no input. The file is written
with newline="" so the output is exactly the entry text, with no
trailing newline added.
"""

import sys

ENTRY = "I reset the router 2 minutes ago; it came back with a new password, a grudge, and a restraining order against me."

MIN_CHARS = 1
MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Raise ValueError unless text passes the sealed 1-140 char gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
        )
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError("entry must be valid UTF-8") from exc


def main():
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"gate rejected entry: {exc}", file=sys.stderr)
        return 1
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
