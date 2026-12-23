#!/usr/bin/env python3
"""Write a reusable two-line image prompt entry.

Line one is a subject-agnostic photographic prompt: a fixed camera
height, one low light source from a fixed side, and a bare setting
leave room for almost any subject. That low left-hand sun is what
forces the single concrete detail named on line two.
"""

import sys
from pathlib import Path

LINES = (
    "35mm photo, [subject] on bare ground, eye level, "
    "low sun from left, empty background, muted colour",
    "its long shadow stretching right",
)
MAX_ENTRY_CHARS = 140


def entry_text() -> str:
    text = "\n".join(LINES) + "\n"
    if not 1 <= len(text) <= MAX_ENTRY_CHARS:
        raise ValueError(f"entry must be 1-{MAX_ENTRY_CHARS} characters")
    return text


def main(argv: list[str]) -> int:
    output = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    text = entry_text()
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text, encoding="utf-8", newline="\n")
    try:
        output.chmod(0o644)
    except OSError:
        pass
    print(text, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
