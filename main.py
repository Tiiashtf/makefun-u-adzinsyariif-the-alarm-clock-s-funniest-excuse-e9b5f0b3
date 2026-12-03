#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse — one short line in the voice of a fed-up alarm clock.

Writes the line deterministically to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Stdlib only, no network, no secrets.

The line (49 characters, inside the 1-100 gate):
    I rang. You hit snooze so many times I unionized.

Why this line: the clock does its job ("I rang"), the owner abuses the
snooze button, and the punch reframes the clock as an overworked employee
who finally unionized — a labor joke landing on snooze material nobody
expects. One clear voice throughout: a clock with a grievance and a
union card. Fresh angle: the rival is not the morning, it is the snooze
button, and the clock's revenge is collective bargaining.

Candidates considered and rejected in this session:
- "I rang nine times. On the tenth, I gave up and let your dreams win."
  Warm surrender, good voice, but the punch is gentle — no surprise turn.
- "I rang. You hit snooze nine times, then blamed me for the traffic."
  Relatable blame-shift, but the traffic twist is a second joke that
  dilutes the clock's own voice.
- "I did ring. You just snoozed me so hard I filed a noise complaint
  against you." Funny escalation, but wordier and the complaint angle is
  a weaker cousin of the union punch.
- "I rang at seven. You negotiated with the snooze button until nine."
  Clean setup, but "negotiated" is a setup without a payoff line.
"""

import os
import sys

LINE = "I rang. You hit snooze so many times I unionized."

# Gate self-check: the entry must be UTF-8 text of 1 to 100 characters,
# a single line, not only white space — refuse to write anything else.
assert 1 <= len(LINE) <= 100, "line outside the 1-100 character gate"
assert "\n" not in LINE and "\r" not in LINE, "line must be one line"
assert LINE.strip(), "line must not be only white space"
LINE.encode("utf-8")


def _clear_contents(path):
    """Remove only the contents of path, never path itself.

    Best-effort: a stale item we cannot remove (e.g. root-owned inside a
    sticky parent) must not fail the run — the entry.txt write below is
    what the gate checks.
    """
    import shutil

    for name in os.listdir(path):
        target = os.path.join(path, name)
        try:
            if os.path.islink(target) or not os.path.isfile(target):
                if os.path.isdir(target) and not os.path.islink(target):
                    shutil.rmtree(target)
                else:
                    os.unlink(target)
            else:
                os.unlink(target)
        except OSError:
            pass


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    _clear_contents(out_dir)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
