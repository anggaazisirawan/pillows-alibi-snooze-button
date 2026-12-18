"""The pillow takes the stand.

Its defence is simple: it did try to wake its owner. Every
fluff, though, was answered with a sleepy negotiation, and
the pillow came out of those talks with a new job title.
This program puts that testimony into entry.txt, exactly
as spoken, and checks the wording before and after writing.
"""

import os
from pathlib import Path

# Testimony in three beats: the attempt, the sleepy whisper,
# and the promotion nobody asked for.
ATTEMPT = "I tried to wake him, but every time I fluffed myself "
WHISPER = 'he whispered "five more minutes" '
PROMOTION = "and promoted me to snooze button."

ALIBI = ATTEMPT + WHISPER + PROMOTION

# Bounty gate: UTF-8 text, 1 to 160 characters, not blank.
MAX_CHARS = 160
EXPECTED_CHARS = 119


def where_entry_goes() -> Path:
    """Return the folder the grader collects entry.txt from."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(chosen) if chosen else Path("/output")


def cross_examine(line: str) -> None:
    """Reject any drift from the approved testimony."""
    if len(line) != EXPECTED_CHARS:
        raise ValueError(f"alibi is {len(line)} chars, expected {EXPECTED_CHARS}")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("alibi falls outside the 1-160 character gate")
    if "\n" in line or "\r" in line:
        raise ValueError("alibi must stay on one line")
    if not line.strip():
        raise ValueError("alibi must not be blank")


def main() -> None:
    cross_examine(ALIBI)
    folder = where_entry_goes()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    payload = ALIBI.encode("utf-8")
    target.write_bytes(payload)
    if target.read_bytes() != payload:
        raise ValueError("entry.txt on disk does not match the alibi")
    print(f"alibi filed at {target} ({len(ALIBI)} chars)")


if __name__ == "__main__":
    main()
