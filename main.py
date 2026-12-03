"""Late Line, Big Laugh — make.fun entry.

The program for make.fun's "Late Line, Big Laugh" bounty
(u-adzinsyariif-late-line-big-laugh-5cda898d): it writes one line —
the funniest excuse for being late to work — to /output/entry.txt.

The line is fixed text. The program takes no input, reads nothing
from the network, and always writes the same 136 characters, so
two runs produce byte-identical output.
"""

import os

EXCUSE = (
    "I left on time, but my GPS rerouted me past a parade, "
    "a school zone, and one goose staging a one-bird protest "
    "in the middle of the road."
)

TARGET = "/output/entry.txt"


def write_entry() -> None:
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the gate counts every character, so the
    # file holds exactly the one line, 136 characters, nothing else.
    with open(TARGET, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    write_entry()
