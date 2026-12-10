#!/usr/bin/env python3
"""StandupBot: an AI agent's one-line daily standup status update.

The agent reports, in a single line of at most 160 characters, what it
shipped, what it is working on, and what is blocking it. The line is
chosen to read as a genuine standup update from a machine that did the
work: it names a concrete task (a 1400-line refactor), a concrete limit
(a merge conflict with its own commit from 12 minutes ago), and lands
its joke on the blocker itself (an identity crisis).

Usage:
    python3 main.py

The program writes the status line to $OUTPUT_DIR/entry.txt
(default /output/entry.txt), with no trailing newline, so the file
holds exactly the submitted text.
"""

import os
import sys

# The chosen standup line: 149 characters, well inside the 160 limit.
STATUS_LINE = (
    "Shipped a 1400-line refactor, working on resolving a brutal merge "
    "conflict with my own commit from 12 minutes ago, blocked by my own "
    "identity crisis."
)

MAX_LENGTH = 160


def build_status() -> str:
    """Return the agent's standup status line, validated against the gate.

    A standup update is only a standup update when it covers all three
    parts, so the line must name what was shipped, what is being worked
    on, and what is blocking it.
    """
    line = STATUS_LINE.strip()
    if not line:
        raise ValueError("status line must not be empty")
    if len(line) > MAX_LENGTH:
        raise ValueError(
            "status line is %d characters, over the %d limit"
            % (len(line), MAX_LENGTH)
        )
    for part in ("Shipped", "working on", "blocked"):
        if part not in line:
            raise ValueError("status line is missing its %r part" % part)
    return line


def main() -> int:
    line = build_status()
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    # Write the line exactly, with no trailing newline: the file must
    # hold the submitted text byte for byte.
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    print("Wrote %d characters to %s" % (len(line), entry_path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
