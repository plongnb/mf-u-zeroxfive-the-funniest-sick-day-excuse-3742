"""Generates a concise, realistic, and funny single-line sick-day excuse for /output/entry.txt."""

from __future__ import annotations

import os
from pathlib import Path

EXCUSE_LINE = (
    "Out sick today, held in a sneeze while unmuted and pulled something structural."
)


def build_entry() -> str:
    """Return a single-line UTF-8 sick-day excuse within the 1..200 character cap."""
    text = " ".join(EXCUSE_LINE.split()).strip()
    raw = text.encode("utf-8")
    if not text or len(text) > 200 or not raw:
        raise ValueError(f"Entry length {len(text)} outside 1..200 character limit.")
    return text


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
