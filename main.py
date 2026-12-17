"""The Pillow's Alibi: write one funny line spoken by a guilty pillow.

The program writes a single English line (well under the 160-character
gate) to /output/entry.txt: the pillow's defence for making its owner
late.  The pillow does not deny holding its owner down; it reframes the
delay as witness protection, with the pre-coffee face as the threat it
was protecting everyone from.

Deterministic, standard library only, no network.
"""

import os
import sys

LINE = (
    "Late? I put you in witness protection. Your alarm, your boss, "
    "and your pre-coffee face all called — and given the drool, "
    "I chose mercy."
)


def _out_path():
    if len(sys.argv) >= 2:
        return sys.argv[1]
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    with open(_out_path(), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
