#!/usr/bin/env python3
"""Entry for make.fun's "Funniest Lost Sock Status Update" bounty.

Writes one funny line — a status update in a lost sock's voice — to the
entry file the grader reads.
"""
import os

ENTRY = "Day 12 under the bed. The monsters down here pay ME rent now. Turns out I'm the scary thing in the dark."

# The bounty gate: a single line of 1-120 characters.
MAX_CHARS = 120


def validate(line: str) -> str:
    """Return the line unchanged, or fail loudly if it breaks the gate."""
    if not line or len(line) > MAX_CHARS or "\n" in line or "\r" in line:
        raise ValueError(f"entry breaks the gate: {len(line)} chars, must be one line of 1-{MAX_CHARS}")
    return line


def main() -> None:
    line = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the contents of the output root, never the root itself:
    # the grader mounts it, and removing the root would break the run.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
