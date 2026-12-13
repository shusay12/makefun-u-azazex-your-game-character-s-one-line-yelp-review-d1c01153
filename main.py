#!/usr/bin/env python3
"""Your Game Character's One-Line Yelp Review of How You Play.

Writes a single Yelp-style review line, in the voice of a tutorial NPC,
rating the player who left them standing mid-sentence. Deterministic,
Python 3.13 standard library only.

Output: /output/entry.txt (override with MAKEFUN_OUTPUT_DIR for local runs).
"""

import os
import sys

# The entry: one line, 1-199 characters, English, Yelp-style review by a
# video game character rating the player who controls them.
# Voice: the tutorial NPC. Habit: the player went AFK mid-sentence.
# The one-star glyphs set the tone before the first word; the punchline
# is the NPC still doing their job for an audience of nobody.
ENTRY = (
    "\u2605\u2606\u2606\u2606\u2606 I'm the tutorial NPC. "
    "He left me mid-sentence three hours ago to make a sandwich, "
    "and I'm still here explaining how to jump to an empty room."
)


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 199):
        print(f"entry length {len(text)} out of gate range 1-199", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
  
