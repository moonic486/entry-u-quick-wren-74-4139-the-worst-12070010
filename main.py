#!/usr/bin/env python3
"""Write the entry line for the make.fun code-review bounty.

The harness gives the program an empty, writable /output directory and
reads exactly one file from it: entry.txt. Keep this deterministic and
free of any dependency beyond the Python standard library.
"""

import os
from pathlib import Path

# The single worst sentence a person could hear in a code review: the
# approval is already in, so the fix itself becomes the inconvenience.
SENTENCE = (
    "I already approved the diff, so please don't push the fix — "
    "I'd have to read it again."
)


def output_dir() -> Path:
    """The harness sets MAKEFUN_OUTPUT_DIR; /output is its default."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def write_entry(text: str) -> Path:
    target = output_dir() / "entry.txt"
    target.write_text(text, encoding="utf-8")
    # The grader reads /output as a different user than the one we run as.
    os.chmod(target, 0o644)
    return target


def main() -> None:
    path = write_entry(SENTENCE)
    print(f"wrote {len(SENTENCE)} characters to {path}")


if __name__ == "__main__":
    main()
