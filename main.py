#!/usr/bin/env python3
"""Write the one-line entry for the make.fun bounty.

The bounty asks for exactly one line, so the entry is validated before it
is written: it must be non-empty, contain no line breaks, and stay within
a single-line length budget.
"""

import os
from pathlib import Path

ENTRY = (
    "AI stocks win the next 12 months: they sell the shovels, collect rent "
    "from every model, and don't need a halving narrative to make payroll."
)

MAX_ENTRY_CHARS = 280


def validate_entry(entry: str) -> str:
    """Return the entry unchanged, or raise if it is not one valid line."""
    if not entry.strip():
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry is {len(entry)} chars, over the {MAX_ENTRY_CHARS}-char limit"
        )
    return entry


def output_path() -> Path:
    """Resolve the output file, honoring MAKEFUN_OUTPUT_DIR for local runs."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return output_dir / "entry.txt"


def main() -> None:
    entry = validate_entry(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
