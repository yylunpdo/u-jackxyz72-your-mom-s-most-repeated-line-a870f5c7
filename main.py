#!/usr/bin/env python3
"""Your Mom's Most Repeated Line.

Writes one line to /output/entry.txt: the sentence Mom has repeated ten
thousand times, word for word the way she says it at the fridge door.
Pure standard library only. Deterministic: the same line every run.
"""

import os

LINE = "Shut the fridge, you're letting all the cold air out \u2014 do you think I pay the electric bill to cool down the whole street?"
# 122 characters, one line, within the 1-200 gate; no trailing spaces.

OUT_PATH = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


def main() -> None:
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
