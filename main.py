#!/usr/bin/env python3
"""One Line, No Mercy: roast this codebase in a single line.

The mess is the circular import everyone is afraid to touch: utils.py
grew so central that it imports the application that imports it, so
every refactor starts by negotiating with the dependency graph
instead of changing code. Hostage negotiation is the honest name for
that meeting, and every developer who has untangled one knows it.
Revision: tightened the opening to "Our utils.py is so powerful" so
the specific flaw lands in the first five words, with no filler.
"""

import os
from pathlib import Path

LINE = (
    "Our utils.py is so powerful it imports the app that imports it; "
    "every refactor begins as a hostage negotiation."
)

MIN_CHARS = 1
MAX_CHARS = 180


def check_gate(text: str) -> str:
    """Return text unchanged when it passes the bounty gate."""
    if text != text.strip():
        raise ValueError("entry must not carry padding")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on one line")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry is %d chars, gate allows %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        raise ValueError("entry is only whitespace")
    text.encode("utf-8")
    return text


def output_path() -> Path:
    """Resolve where entry.txt belongs for this run.

    The harness reads /output/entry.txt; MAKEFUN_OUTPUT_DIR only lets a
    local verifier rerun the same program into a scratch folder twice
    and compare the bytes without touching the judged location.
    """
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(folder) / "entry.txt"


def main() -> None:
    line = check_gate(LINE)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")
    print("wrote %s (%d chars)" % (target, len(line)))


if __name__ == "__main__":
    main()
