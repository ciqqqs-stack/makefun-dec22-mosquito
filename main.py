#!/usr/bin/env python3
"""Write the mosquito's one-liner to entry.txt and print it."""
import os
from pathlib import Path

ENTRY = (
    "3:07 a.m., by your headboard: bit your left ankle, buzzed your ear. "
    "Dinner first, concert after."
)


def main() -> None:
    # The grader reads entry.txt from MAKEFUN_OUTPUT_DIR when it is set.
    output_dir = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
