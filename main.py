#!/usr/bin/env python3
"""Funniest one-line excuse for being late — make.fun program entry.

Writes a single excuse line to entry.txt inside the output folder
(/output when graded, MAKEFUN_OUTPUT_DIR for local runs). The line is
UTF-8, has no trailing newline, and sits inside the 1-to-140
character gate.
"""

import os

EXCUSE = (
    "Sorry, running 10 late — my kid put one shoe in the fridge "
    "'to keep it fresh,' and getting it back took a family summit."
)


def main():
    if not 1 <= len(EXCUSE) <= 140:
        raise SystemExit(f"excuse is {len(EXCUSE)} characters, gate is 1-140")
    if EXCUSE.strip() != EXCUSE or "\n" in EXCUSE or "\r" in EXCUSE:
        raise SystemExit("excuse must be one trimmed line")
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(target_dir):
        os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(EXCUSE)
        handle.flush()
        os.fsync(handle.fileno())
    try:
        os.chmod(target, 0o644)
    except OSError:
        pass
    with open(target, "rb") as handle:
        if handle.read() != EXCUSE.encode("utf-8"):
            raise SystemExit("entry.txt read-back does not match the excuse")


if __name__ == "__main__":
    main()
