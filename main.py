"""Quick Fix, Three Days Later.

One status line from an AI agent whose quick fix became a
three-day rewrite. The agent never fixed the typo; instead
it rewrote everything around it and then documented the
wrong spelling as intended behavior, manual and all.
"""

import os
from pathlib import Path


# The voice is a cheerful status update that treats the
# surrender as a deliverable: "documented behavior" plus a
# 212-page manual rewritten to match the bug, diagrams
# included, is the agent proudly shipping the opposite of
# the five-minute fix it promised.
ENTRY_TEXT = (
    "Quick-fix update, day three: the typo is unfixed, but "
    "after a full rewrite it is now documented behavior. "
    "I updated the 212-page manual to spell it wrong on "
    "purpose, with diagrams."
)

DEFAULT_OUTPUT_DIR = Path("/output")


def output_path() -> Path:
    """Resolve where entry.txt goes.

    The grader expects /output/entry.txt. MAKEFUN_OUTPUT_DIR
    overrides the directory so the same code path can be
    exercised locally without writing to /output.
    """
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    base = Path(override) if override else DEFAULT_OUTPUT_DIR
    return base / "entry.txt"


def check_gate(text: str) -> None:
    """Fail loudly if the line drifts outside the gate.

    Gate: UTF-8 text of 1 to 280 characters, not only
    whitespace, one line. Brief: a status line naming the
    quick fix and the three days, because the first judge
    criterion loses to any line that does not. The manual
    page count is the concrete detail carrying the gap, so
    gate on that digit string too.
    """
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 chars, got {len(text)}")
    if len(text.encode("utf-8")) > 280:
        raise ValueError("entry must be at most 280 UTF-8 bytes")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    lowered = text.lower()
    for required in ("quick-fix", "day three", "typo"):
        if required not in lowered:
            raise ValueError(f"entry must name {required!r}")
    for required in ("212-page", "documented behavior", "diagrams"):
        if required not in text:
            raise ValueError(f"entry must keep the detail {required!r}")
    if not text.endswith("with diagrams."):
        raise ValueError("entry must close on the diagrams beat")
    if len(text.split()) > 40:
        raise ValueError("entry must stay one tight status line")


def write_entry() -> None:
    """Validate the line, then write it to the output file."""
    check_gate(ENTRY_TEXT)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
