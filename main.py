"""Entry for make.fun bounty: What Your Rice Cooker Has Been Waiting to Say.

Writes the single chosen line to entry.txt in the output directory.
Gate: UTF-8 text of 1 to 140 characters, not only white space.
"""

import os
from pathlib import Path

LINE = (
    "I click to warm and wait in the dark for hours, just so your "
    "2 a.m. self finds one thing in this house still ready."
)


def validate(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not (1 <= len(line) <= 140) or not line.strip():
        raise ValueError("entry line fails the 1-140 character gate")
    line.encode("utf-8")  # gate requires UTF-8 text


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
