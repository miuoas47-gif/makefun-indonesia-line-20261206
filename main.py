#!/usr/bin/env python3
"""Indonesia in One Line — make.fun bounty entry.

Writes a single sentence capturing Indonesia to
$MAKEFUN_OUTPUT_DIR/entry.txt. The line is a fixed constant:
no arguments, no clock, no randomness, no network, so every
run produces byte-identical output. One sentence, one angle:
an archipelago of seventeen thousand islands, felt in a single
morning — steam, scooters, and a stranger's hospitality.
"""

import os

LINE = (
    "Seventeen thousand islands share one sunrise: Indonesia is where "
    "volcanoes steam over emerald rice terraces, scooters weave through "
    "night markets, and a stranger hands you a glass of sweet tea "
    "before asking your name."
)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Exactly one line: the sentence plus a trailing newline.
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
