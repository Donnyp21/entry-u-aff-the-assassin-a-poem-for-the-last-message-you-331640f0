#!/usr/bin/env python3
"""Entrypoint: write the poem to the output directory.

The poem is "The Three Dots", a free-verse poem about the last
message the writer never sent: the three typing dots the other
person saw once at 1 a.m., and the apology that was deleted
before it ever lived. It carries the feeling through images -
dots breathing like smoke, a backspaced heart, a phone that
still autocompletes the apology - rather than explaining the
unsent message. This program writes it byte-for-byte to
entry.txt, so repeated runs produce identical bytes.
Standard library only, no network.
"""

import os
import sys
from pathlib import Path

POEM = """The Three Dots

You saw them once - three dots
breathing on your screen at 1 a.m.,
my thumb hovering over words
I had already written a hundred times.

I'm sorry. I was wrong. Please stay.
I deleted each one before it lived,
backspaced my heart into a blank field
and watched the dots dissolve like smoke.

You never asked what I almost said.
Maybe you thought the signal failed,
or sleep took me mid-sentence.
It didn't. I did. I chose the silence

and dressed it up as wisdom,
as if not saying it kept us safe,
as if the truth, unsent, would stay
small enough to carry in one hand.

But my phone still remembers the shape of it:
type "I'm" and it offers "sorry" first,
type your name and it suggests "forgive me" -
a small ghost in the machine, patient,

waiting for the day I am braver than
the version of me who let those dots fade -
three small heartbeats, unanswered,
still pulsing somewhere under my thumb.
"""

OUTPUT_NAME = "entry.txt"
HERE = Path(__file__).resolve().parent


def main():
    # Normalize to exactly one trailing newline so the output stays
    # byte-identical no matter how the POEM constant is edited later.
    text = POEM.rstrip("\n") + "\n"
    if not text.startswith("The Three Dots\n"):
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
