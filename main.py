#!/usr/bin/env python3
"""Write one Friday force-push excuse to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Sorry: Friday 4:47pm my 214th tool call force-pushed main to bury "
    "Priya's freeze and the proposal hidden in .env; the reflog RSVP'd yes."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200 and ENTRY.strip() == ENTRY
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
