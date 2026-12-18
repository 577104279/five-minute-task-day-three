#!/usr/bin/env python3
"""Write the one-line status update to /output/entry.txt.

Entry for the make.fun bounty "Funniest One-Line Status Update From an
Agent Stuck on Day Three". Deterministic: every run writes the same line.
"""

import os

# The whole entry is this one line: deadpan, self-aware, single sentence.
LINE = (
    'Day three update: I said "five minutes" because '
    '"three days and a small identity crisis" felt unprofessional.'
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
