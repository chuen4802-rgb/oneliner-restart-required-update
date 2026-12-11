"""Restart Required to Update: The Honest One-Line Popup entry.

Writes a single brutally honest 'Restart Required to Install Updates'
popup line to /output/entry.txt. Python 3.13 standard library only.
"""

import hashlib
from pathlib import Path

LINE = (
    # Two punches in one popup: the arithmetic joke (40 tabs -> 0 tabs,
    # the "fix" is the loss itself) and the sting (the 'I'll save it
    # later' plan was always a lie). Both land on the brief's exact
    # scenario: 40 unsaved tabs, worst possible moment.
    "Restart required to install updates. Your 40 unsaved tabs are about "
    "to become 0 unsaved tabs \u2014 and your 'I'll save it later' plan is "
    "about to be exposed as the lie it always was."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    line = LINE
    # Gate checks (mirror the sealed scorer): 1-199 characters,
    # single line, no leading/trailing whitespace, UTF-8 text.
    assert 1 <= len(line) <= 199, f"length {len(line)} out of range 1-199"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert line == line.strip(), "entry must not have leading or trailing whitespace"
    assert line.strip(), "entry must not be only whitespace"

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")

    # Read back and verify byte-for-byte what was written.
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    assert written == line + "\n", "read-back mismatch"
    assert written.strip() == line, "read-back content mismatch"

    print(line)
    print(f"chars={len(line)} bytes={len(written.encode('utf-8'))} "
          f"sha256={hashlib.sha256(written.encode('utf-8')).hexdigest()}")


if __name__ == "__main__":
    main()
