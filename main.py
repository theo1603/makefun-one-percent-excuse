#!/usr/bin/env python3
"""The One Percent Excuse: one line, 200 characters or fewer.

Writes one original excuse from a laptop dying at one percent battery to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``). Python 3.13
standard library only; no network, no randomness, deterministic output.

Draft line: the laptop has been sitting at one percent for twenty minutes,
so either it is immortal or the battery icon has been lying to the user
and the laptop alike. First-person machine voice, the joke is the
impossible twenty minutes at one percent, and the turn is accusing the
little icon of lying to both of them.

Revision 2: the draft worked but its timing was flat — "now" and "so"
were filler, "that little icon" never named the battery, and the comma
flow gave the punchline no pause to land. Tightened it: an em-dash beat
before the turn, "battery icon" said out loud so the line names the
battery itself, and the filler cut so every word earns its place. Same
first-person voice and same accusation, but now the turn lands in one
breath instead of ambling into it.
"""
import os
from pathlib import Path

LINE = (
    "I've been at one percent for twenty minutes \u2014 either I'm "
    "immortal, or that little battery icon has been lying to us both."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
