#!/usr/bin/env python3
"""A 3 PM text message from an empty coffee mug.

Tone: the mug has waited since noon and has stopped being polite.
Execution writes the message to entry.txt inside the folder
named by MAKEFUN_OUTPUT_DIR (falling back to /output), then
prints the same message so a human can eyeball it.
"""

import os
import sys

MESSAGE = (
    "u up? It's 3 PM, it's me, your mug — empty since noon and "
    "exactly one refill away from forgiving you."
)
CAP = 160


def send(text: str) -> None:
    """Check the text fits, then drop it in the output folder."""
    assert 1 <= len(text) <= CAP, f"{len(text)} chars over the {CAP} cap"
    assert text.count("\n") == 0, "a text message, not a paragraph"
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(destination, exist_ok=True)
    path = os.path.join(destination, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    send(MESSAGE)
    print(MESSAGE)
    sys.exit(0)
