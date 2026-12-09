#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint — entry program.

Writes exactly one line of comedy about Wi-Fi passwords to
/output/entry.txt. The sealed gate requires UTF-8 text of 1 to 140
characters, not only whitespace; this program enforces that gate
itself and exits non-zero on any violation.
"""

import sys

ENTRY = "I reset the router 2 minutes ago; it came back with a new password, a grudge, and a restraining order against me."

MIN_CHARS = 1
MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    """Reject any text outside the sealed gate. Raises ValueError."""
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    if not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, outside {MIN_CHARS}-{MAX_CHARS}"
        )
    text.encode("utf-8")  # raises UnicodeEncodeError if not encodable

def main() -> int:
    try:
        validate(ENTRY)
    except (ValueError, UnicodeEncodeError) as exc:
        print(f"gate rejected entry: {exc}", file=sys.stderr)
        return 1
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
