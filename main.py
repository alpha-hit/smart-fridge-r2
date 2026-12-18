#!/usr/bin/env python3
"""What Your Smart Fridge Judges You For at 2 AM — round 2 entry.

Writes exactly one sentence to /output/entry.txt (the grader's path),
or to $OUTPUT_DIR/entry.txt when OUTPUT_DIR is set for local testing.
Gate: UTF-8 text, 1-180 characters, one short sentence.

Judge criteria (published brief): stays on the premise (smart fridge,
family group chat, fourth opening, 2 AM), punchline in the final words,
relatable 2 AM specificity, originality, clean family-friendly English.
Round 1 lesson applied as principle only: an exact timestamp, the
fourth-opening count, one specific ritual, and a direct address to the
family landed well; this round keeps that skeleton with a fresh ritual
and a fresh twist, repeating none of the round 1 wording.

Three original variants drafted this session:

A. "2:14 AM, fourth opening: he slid the pickle jar two inches left,
   nodded at it like a coworker, took nothing, and left — family,
   we're being managed."
   CHOSEN. The ritual is visual and oddly tender (rearranging one jar,
   nodding to it, taking nothing), the coworker simile is a fresh
   angle away from the saturated cheese/cake/diet clusters, and the
   laugh turns on the final three words: the fridge reframes a snack
   run as workplace management, addressed straight to the family chat.

B. "Fourth opening, 2:09 AM: she whispered 'just checking' to the
   eggs, took nothing, and eased me shut like I might tell — I just
   did."
   Rejected: the betrayal twist ("I just did") is the same mechanism
   that carried round 1 and is heavily used across the field, so it
   reads as a retread even with new props; "just checking" is also a
   familiar fridge-line phrase.

C. "2:17 AM, opening four: he saluted the leftover rice, drank water
   straight from the jug, and whispered 'we never met' — sir, this
   is the group chat."
   Rejected: three gags compete in one sentence, so no single image
   lands; the closing "this is the group chat" tag is a borrowed
   meme shape rather than a fridge-voice twist, and the jug detail
   dilutes the fourth-opening premise.

Length check: the chosen line is 148 characters, inside the 180 cap,
with the premise (timestamp + fourth opening) in the first four words
so no opening words are spent on setup. The trailing newline the
program writes is file formatting; the sentence itself is the entry.
"""

import os
from pathlib import Path

ENTRY = (
    "2:14 AM, fourth opening: he slid the pickle jar two inches left, "
    "nodded at it like a coworker, took nothing, and left \u2014 family, "
    "we're being managed."
)


def output_path() -> Path:
    """Return where entry.txt belongs: $OUTPUT_DIR, else /output."""
    override = os.environ.get("OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, f"entry length {len(ENTRY)} outside gate"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "one sentence only"
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
