#!/usr/bin/env python3
"""Planet Earth v2.0 patch note entry.

Writes a single original patch-note line to /output/entry.txt.
Stdlib only; paths resolved from this file, never from the cwd.
"""

import os

LINE = (
    "Nerfed mosquitoes: bite damage reduced by 60%, "
    "but they now spawn in squads of five at 3 a.m."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 180, f"line is {len(text)} chars, must be 1-180"
    assert text.strip(), "line must not be only whitespace"
    assert "\n" not in text, "patch note must be a single line"
    # Exactly the line, no trailing newline: the gate counts every character.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
