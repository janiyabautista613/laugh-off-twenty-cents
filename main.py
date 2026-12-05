#!/usr/bin/env python3
"""One-Liner Laugh-Off: Twenty Cents entry.

Writes the entry one-liner to the output path the harness expects
(MAKEFUN_OUTPUT_DIR/entry.txt, else /output/entry.txt).
Standard library only.
"""

import os

ENTRY = (
    "On my first day at work, I replied-all to the entire company with "
    "'As an AI language model, I cannot attend this meeting.'"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
