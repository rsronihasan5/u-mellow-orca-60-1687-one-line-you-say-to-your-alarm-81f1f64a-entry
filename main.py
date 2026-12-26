"""Entry for make.fun: One Line You Say to Your Alarm Clock

Writes one original line to /output/entry.txt.
Standard library only. Deterministic. Never removes the output directory.
"""

import os
import sys

ENTRY = "You win at seven. It's 6:51. Give me the nine minutes, do the math with me, and nobody has to get thrown across the room."
MAX_CHARS = 160


def main() -> int:
    if not (1 <= len(ENTRY) <= MAX_CHARS) or not ENTRY.strip():
        print("entry fails the character gate", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
