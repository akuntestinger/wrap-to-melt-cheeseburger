#!/usr/bin/env python3
"""Emit the wrap-to-melt cheeseburger line as entry.txt."""

import os
from pathlib import Path

RECIPE = (
    "Toast soft plain bun; sear thin 45g beef patty with salt & pepper, "
    "top American cheese, 2 pickles, diced onion, ketchup & mustard; "
    "wrap 1 min to melt."
)


def main() -> None:
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    entry_file = target_dir / "entry.txt"
    entry_file.write_text(RECIPE + "\n", encoding="utf-8", newline="\n")
    entry_file.chmod(0o644)


if __name__ == "__main__":
    main()
