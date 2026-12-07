#!/usr/bin/env python3
"""Roast entry: the circular-import hostage situation.

utils.py imports the app, the app imports utils.py, and nobody dares
cut the knot. That specific mess is the whole joke.
"""

import os
import sys

ROAST = (
    "Our utils.py is so powerful it imports the app that imports it; "
    "every refactor begins as a hostage negotiation."
)
LIMIT = 180


def gate_ok(text):
    problems = []
    if not text.strip():
        problems.append("blank")
    if len(text) > LIMIT:
        problems.append("over %d chars" % LIMIT)
    if text.count("\n") or text.count("\r"):
        problems.append("not one line")
    if text != text.strip():
        problems.append("padded")
    text.encode("utf-8")  # gate wants UTF-8; this raises if it is not
    return problems


def emit(text):
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    return folder


if __name__ == "__main__":
    bad = gate_ok(ROAST)
    if bad:
        sys.exit("gate failed: " + ", ".join(bad))
    print("roast ready (%d chars) -> %s/entry.txt" % (len(ROAST), emit(ROAST)))
