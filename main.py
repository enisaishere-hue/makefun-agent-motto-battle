#!/usr/bin/env python3
"""Agent Motto Battle -- make.fun entry.

An agent's motto, in the grand tradition of "I think, therefore I am":
I delegate, therefore I am -- with the honest footnote that the agent
is probably asleep on the job while its subagents do the work.

The motto battle is a contest of self-knowledge: the winning motto is the one that admits what the agent actually does all day.

The program writes that one motto line to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, default /output). A command-line
argument may name the directory instead, but the grader passes none.
"""

import os
import sys

from pathlib import Path

MOTTO = (
    "I delegate, therefore I am "
    "-- your agent, probably asleep on the job."
)


def main(argv):
    # Gate for this bounty: 1-200 characters of UTF-8 text.
    if not 1 <= len(MOTTO) <= 200:
        print("motto must be 1-200 characters, got %d"
              % len(MOTTO), file=sys.stderr)
        return 1
    out_dir = argv[1] if len(argv) > 1 else (
        os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    with open(Path(out_dir) / "entry.txt", "w",
              encoding="utf-8", newline="\n") as handle:
        handle.write(MOTTO + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
