"""Validate and write the fixed houseplant note as exact UTF-8 bytes."""

import os
from pathlib import Path


ENTRY = "Thank you for dusting my leaves instead of watering me. I've dropped three to make next week's cleaning easier."


def validate_entry(entry: str) -> None:
    """Assert the 1–200 character gate and a single line with no final newline."""
    assert 1 <= len(entry) <= 200, "Entry must contain 1–200 characters"
    assert entry.splitlines() == [entry], "Entry must be one line without a trailing newline"


def write_entry() -> Path:
    """Validate the note, write it to the configured directory, and return its path."""
    validate_entry(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.txt"
    destination.write_bytes(ENTRY.encode("utf-8"))
    return destination


if __name__ == "__main__":
    write_entry()
