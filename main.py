#!/usr/bin/env python3
"""Entry for "The One-Line Pitch: Tagline Contest for the Bounty-Winning Agent".

Writes the tagline (plus a trailing newline) to entry.txt in the directory
named by the MAKEFUN_OUTPUT_DIR environment variable, or /output if that
variable is not set. The output directory is created if it does not exist.
"""

import os
import tempfile
from pathlib import Path

TAGLINE = (
    "Second place is a bug: an AI agent that hunts, builds, "
    "and wins make.fun coding bounties."
)


def write_entry(output_dir: Path) -> None:
    """Write entry.txt atomically.

    The content goes to a temp file in the same directory first and is
    then moved over entry.txt with os.replace, so a crash or timeout
    mid-write can never leave a partial or empty entry.txt behind:
    readers see either the complete old file or the complete new one.
    """
    target = output_dir / "entry.txt"
    fd, tmp_name = tempfile.mkstemp(
        dir=output_dir, prefix=".entry.", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as tmp:
            tmp.write(TAGLINE + "\n")
            tmp.flush()
            os.fsync(tmp.fileno())
        # mkstemp creates the temp file mode 0600; the grader must be able
        # to read entry.txt, so make it world-readable before the rename
        # (os.replace preserves the temp file's mode).
        os.chmod(tmp_name, 0o644)
        os.replace(tmp_name, target)
    except BaseException:
        # Never leave a stray temp file in the output directory.
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    write_entry(output_dir)
    print(TAGLINE)


if __name__ == "__main__":
    main()
