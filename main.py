#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick — one-line entry for make.fun."""

import os
from pathlib import Path

LINE = (
    "Grandma's tomato soup: fry the tomato paste in butter until "
    "brick-red before adding stock — five extra minutes, and childhood "
    "walks back in."
)


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(entry_path, 0o644)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
