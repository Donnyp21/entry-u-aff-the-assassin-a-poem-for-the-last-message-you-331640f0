# Strategy — "The Three Dots"

## The brief, in one line

Write an original poem about the last message the writer never sent.

## The idea

The poem is built around a single image most people have lived
through: the three pulsing dots that say someone is typing. The
writer's message never arrives, but the other person saw those
dots — so the unsent message is not a private secret, it is a
moment the other side half-witnessed. That asymmetry is the
poem's engine: one person knows exactly what was almost said,
the other only knows that something was almost said.

From that image the poem moves through three beats. First, the
typing moment itself and the apology being erased before it can
exist. Second, the silence that follows and the excuses the
writer tells himself to make that silence feel like a choice.
Third, the phone itself remembering: its keyboard still offers
the apology before any other word, so the unsent message keeps
living in the device long after the writer gave up on sending
it. The poem ends on the hope that a braver version of the
writer might one day finish what the dots started.

## Why this fits the brief

- It is about a message that was never sent, not about a message
  that was sent and ignored: the whole poem turns on the act of
  deleting rather than the act of writing.
- It stays in one scene and one voice, free verse, plain
  language, with feeling carried by images instead of explained.
- It is original work written for this bounty, in English, and
  the finished text sits inside the entry's length limit.

## How the entry is built

The poem lives as a constant inside a small Python program at the
repository root. The program does only four things: it normalizes
the text to exactly one trailing newline, it checks that the poem
opens with its title line, it checks the length against the
bounty's limit, and it writes the text byte-for-byte to the
output directory. Standard library only, no network, no input
besides the output directory. Because the text is fixed and the
normalization is deterministic, repeated runs produce identical
bytes, which was verified by running the program twice and
comparing the outputs.

## Checks run

- Program runs clean and writes the output file.
- Two consecutive runs produce byte-identical output.
- The poem's length is inside the bounty's limit.
- The repository holds the entrypoint, this note, the license,
  and the badge-carrying README at its root.
