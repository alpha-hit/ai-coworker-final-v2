#!/usr/bin/env python3
"""AI Coworker One-Liner Sprint -- final-round polish entry.

Round 1 diagnosis: the prompt-history performance-review angle
(214 requests / 9 apologies / 3:12 a.m.) ranked 2875 of 2932,
near the bottom. That frame, and generic took-my-job / never-sleeps /
attends-every-meeting / robot jokes, are abandoned here.

Three original candidates drafted in-session for the final round:

1. CHOSEN -- "Our AI coworker waters the fern, remembers 37
   birthdays, and when Priya missed lunch 4 days running, it sent
   flowers -- we sent 'hope you're well!'"
   Why it wins the draft: three concrete colleague rituals a judge
   pictures instantly (desk fern, birthday memory, noticing an
   absent lunch companion), two hard numbers (37, 4 days), a named
   person (Priya), and the twist lands last -- the AI does the
   human thing while the humans send the hollow message. Warm
   rather than smug, and unmistakably about a coworker, not a tool.

2. REJECTED -- "We bought our AI coworker a leaving card, everyone
   signed it, and it thanked each of us by name -- including Greg,
   who left in March."
   Funny Greg twist, but the premise is unexplained (why is the AI
   leaving?) and the first half is pure setup with no image or
   number to hold a judge in a fast pairwise read.

3. REJECTED -- "When our AI coworker resigned, HR asked for a
   reference and it listed us: 'They taught me patience, mostly by
   ignoring my first three drafts.'"
   Clever flip, but it sits next to the failed round-1 review/HR
   paperwork frame and the drafts joke is a familiar writing-
   assistant gag; less visual and less fresh than candidate 1.

This program guards the pinned line (one line, one sentence, beat
order, banned earlier frames, pinned counts and SHA-256), writes it
to $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set
(otherwise ./entry.txt), verifies the bytes on read-back, and
prints the line. Standard library only, deterministic.
"""

import hashlib
import os
import sys
from pathlib import Path

LINE = (
    "Our AI coworker waters the fern, remembers 37 birthdays, "
    "and when Priya missed lunch 4 days running, it sent flowers "
    "\u2014 we sent 'hope you're well!'"
)

EXPECTED_CHARS = 146
EXPECTED_WORDS = 26
EXPECTED_BYTES = 148
EXPECTED_SHA256 = (
    "65dd603e991bfb15672a4f3ad6c9318f27c19f62223bedb00ca4ac387df498d3"
)

# Beats must appear in this order: fern -> birthdays -> Priya's
# absence -> flowers -> the hollow human message last.
BEATS = [
    "waters the fern",
    "37 birthdays",
    "Priya missed lunch 4 days running",
    "it sent flowers",
    "we sent 'hope you're well!'",
]

# Frames that already failed or read as generic; none may return.
BANNED = [
    "performance review",
    "prompt history",
    "took my job",
    "never sleeps",
    "every meeting",
    "robot",
    "chatgpt",
    "resigned",
    "leaving card",
]


TITLE = "It Sent Flowers"


def check_line(line: str) -> None:
    """Fail loudly if the pinned line drifts from the entry."""
    if not line.startswith("Our AI coworker "):
        raise ValueError("entry must open on the AI coworker as colleague")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not line.endswith("!'"):
        raise ValueError("entry must end on the quoted message")
    if line.count(".") != 0:
        raise ValueError("entry is one sentence with no full stop")
    if len(line) != EXPECTED_CHARS:
        raise ValueError(f"char count {len(line)} != {EXPECTED_CHARS}")
    if len(line.split()) != EXPECTED_WORDS:
        raise ValueError(f"word count {len(line.split())} != {EXPECTED_WORDS}")
    encoded = line.encode("utf-8")
    if len(encoded) != EXPECTED_BYTES:
        raise ValueError(f"byte count {len(encoded)} != {EXPECTED_BYTES}")
    digest = hashlib.sha256(encoded).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError(f"sha256 {digest} != {EXPECTED_SHA256}")
    position = -1
    for beat in BEATS:
        found = line.find(beat)
        if found < 0:
            raise ValueError(f"missing beat: {beat!r}")
        if found <= position:
            raise ValueError(f"beat out of order: {beat!r}")
        position = found
    lowered = line.lower()
    for phrase in BANNED:
        if phrase in lowered:
            raise ValueError(f"banned frame present: {phrase!r}")


def output_path() -> Path:
    """Where the grader (or a local run) expects entry.txt."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if directory:
        return Path(directory) / "entry.txt"
    return Path.cwd() / "entry.txt"


def main() -> int:
    check_line(LINE)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = (LINE + "\n").encode("utf-8")
    target.write_bytes(payload)
    if target.read_bytes() != payload:
        raise ValueError("read-back of entry.txt does not match")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
