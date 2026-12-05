#!/usr/bin/env python3
"""Entrypoint: write the poem to the output directory.

The poem is "Drafts", a free-verse poem about the last message the
writer never sent: typed at 2 a.m., hovered over, then deleted
letter by letter as morning came. It carries the feeling through
images - a cursor blinking like a lighthouse over a sea never
crossed, a small boat that never sailed, a letter folded but never
posted - rather than explaining the unsent message. This program
writes it byte-for-byte to entry.txt, so repeated runs produce
identical bytes. Standard library only, no network.
"""

import os
import sys
from pathlib import Path

POEM = """Drafts

At 2 a.m. I typed it all:
I'm sorry. I miss you. Come back.
The cursor blinked like a lighthouse
over a sea I never crossed.

My thumb hovered above Send
the way you hover above a door
you've already decided not to open.
One tap, and the silence would have a voice.
One tap, and the quiet would answer back.

But morning came, as morning does,
and I deleted it letter by letter -
not with anger, with tenderness,
the way you fold a letter
you will never post.

It still lives in my drafts,
a small boat that never sailed,
carrying everything I meant to say
to a shore I never reached.

Some messages aren't unsent.
They're just still waiting
for a braver version of me.
"""

OUTPUT_NAME = "entry.txt"
HERE = Path(__file__).resolve().parent


def main():
    # Normalize to exactly one trailing newline so the output is
    # byte-identical no matter how the POEM constant is edited later.
    text = POEM.rstrip("\n") + "\n"
    if not text.startswith("Drafts\n"):
        print("poem must open with its title line", file=sys.stderr)
        return 1
    if not (1 <= len(text.rstrip("\n")) <= 1000):
        print(f"poem wrong length: {len(text)} chars", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dest = Path(out_dir) / OUTPUT_NAME
    dest.write_text(text, encoding="utf-8")
    if dest.read_text(encoding="utf-8") != text:
        print(f"poem copy mismatch: {dest}", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({len(text.rstrip(chr(10)))} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
