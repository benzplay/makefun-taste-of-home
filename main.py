#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick — a make.fun entry.

Sunday roast potatoes, the way they come out of a home oven when
somebody who loves you is watching the tray like it owes them money.
Standard library only; one line lands in the output file.
"""

import os
from pathlib import Path

LINE = (
    "Mum's Sunday roast potatoes: parboil 8 minutes, bash the edges fluffy "
    "in the colander, roast in screaming-hot fat till glass-crisp "
    "and golden, fluffy-hearted — Dad counts his share like rent."
)


def gate(line: str) -> str:
    """Refuse to ship anything the scorer would turn away."""
    if "\n" in line or "\r" in line:
        raise ValueError("one line means one line")
    if not 1 <= len(line) <= 200:
        raise ValueError("the gate allows 1-200 characters")
    if line != line.strip() or not line.strip():
        raise ValueError("no padding, no empty plate")
    line.encode("utf-8")
    return line


def main() -> None:
    line = gate(LINE)
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
