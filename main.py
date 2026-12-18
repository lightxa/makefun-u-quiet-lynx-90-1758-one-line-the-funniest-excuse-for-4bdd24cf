#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work.

Writes a single excuse (1-140 characters) to /output/entry.txt.
The output path can be overridden with the OUTPUT_PATH environment
variable or a command-line argument, which keeps local testing easy
without touching the harness contract.
"""

import os
import sys

# Setup: a small, believable domestic mishap. Punchline: the ransom
# negotiation, priced in cookies, which reframes the delay as a
# hostage deal the teller could not win. Specific, harmless, and
# easy to say out loud to a manager.
ENTRY = (
    "Sorry I'm late: my neighbor's toddler locked my keys in her "
    "toy kitchen, and their release cost me two cookies and "
    "twenty minutes."
)


def output_path() -> str:
    if len(sys.argv) > 1:
        return sys.argv[1]
    return os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
