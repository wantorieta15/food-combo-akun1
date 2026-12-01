#!/usr/bin/env python3
"""One-line defense of a weird food combo, for the Make Fun bounty.

The program validates the frozen entry line and writes it to the file
the grader reads: $MAKEFUN_OUTPUT_DIR/entry.txt, falling back to
/output when that variable is unset. Nothing else is written anywhere.

Only the Python standard library is used, so no third-party package
is needed at grading time.
"""

import hashlib
import os

ENTRY_TEXT = 'Pickles in a milkshake are not a mistake: the brine cuts the sweet, the cold keeps the crunch, and your face after the first sip is the dessert.'

EXPECTED_SHA256 = "fae49f75c159fc8925fbd27af2b9fba8a6dbecf8210fbda411c8cbf0dfe1f17c"

ENTRY_LIMIT = 200


def check_entry(text):
    """Refuse anything that is not exactly the one frozen line."""
    if len(text.splitlines()) != 1:
        raise ValueError("entry must be exactly one line")
    if len(text) > ENTRY_LIMIT:
        raise ValueError("entry too long: %d chars" % len(text))
    actual = hashlib.sha256(text.encode("utf-8")).hexdigest()
    if actual != EXPECTED_SHA256:
        raise ValueError("entry changed: %s" % actual)


def main():
    check_entry(ENTRY_TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)
    os.chmod(entry_path, 0o644)
    print("wrote %s (%d chars)" % (entry_path, len(ENTRY_TEXT)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
