#!/usr/bin/env python3
"""Houseplant Complaint: a one-line comedy entry for a make.fun bounty.

Prints the entry and writes it to ``entry.txt`` in the output directory
(``$MAKEFUN_OUTPUT_DIR``, or ``/output`` by default) so a grader can read
the exact same line that is shown on stdout.
"""

import os
from pathlib import Path

ENTRY = "I didn't die; I just stopped believing your 'I'll water you tomorrow' was a plan."


def output_path() -> Path:
    """Return the path of the entry file inside the output directory.

    Falls back to the current directory when the configured output
    directory cannot be created (e.g. a plain local run without
    permission to create ``/output``), so the line is never lost.
    """
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        output_dir = Path.cwd()
    return output_dir / "entry.txt"


def main() -> None:
    """Print the entry and save it for the grader."""
    print(ENTRY)
    output_path().write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
