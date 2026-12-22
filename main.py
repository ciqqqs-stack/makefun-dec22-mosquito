#!/usr/bin/env python3
"""Mosquito one-liner entry: writes entry.txt for the grader."""
import os
from pathlib import Path

# The joke names the time, the place, and the bite spot, then lands
# the punchline as the mosquito's five-star review of its host.
ENTRY = (
    "3:07 a.m., headboard: bit your left ankle, buzzed in your ear: "
    "'Five stars. Would bite again.'"
)


def output_path() -> Path:
    """Resolve where the grader expects entry.txt."""
    directory = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    directory.mkdir(parents=True, exist_ok=True)
    return directory / "entry.txt"


def main() -> None:
    assert len(ENTRY) <= 100, f"entry is {len(ENTRY)} chars, limit is 100"
    target = output_path()
    target.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)  # echo for local verification


if __name__ == "__main__":
    main()
