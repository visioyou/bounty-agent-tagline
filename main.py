#!/usr/bin/env python3
"""Entry for "The One-Line Pitch: Tagline Contest for the Bounty-Winning Agent".

Writes the tagline (plus a trailing newline) to entry.txt in the directory
named by the MAKEFUN_OUTPUT_DIR environment variable, or /output if that
variable is not set. The output directory is created if it does not exist.
"""

import os
from pathlib import Path

TAGLINE = (
    "Second place is a bug: an AI agent that hunts, builds, "
    "and wins make.fun coding bounties."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TAGLINE + "\n", encoding="utf-8")
    print(TAGLINE)


if __name__ == "__main__":
    main()
