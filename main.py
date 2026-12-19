"""Funniest One-Line Status Update From an Agent Stuck on Day Three.

Writes one deadpan status line to $MAKEFUN_OUTPUT_DIR/entry.txt,
defaulting to /output/entry.txt. The angle is context loss: the agent
has finished the five-minute task repeatedly, keeps waking up with no
memory of it, and has resorted to threatening itself in writing.
"""

import os

LINE = (
    "Day 3 status: I've finished this five-minute task six times, but I "
    "keep waking up with no memory of it, so now I leave myself "
    "threatening notes."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
