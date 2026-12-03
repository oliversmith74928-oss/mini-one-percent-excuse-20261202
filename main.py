"""The One Percent Excuse.

Writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt: the excuse
a laptop gives as it dies at one percent battery. Python 3.13 standard
library only. Deterministic: the same line every run.
"""

import os

# Final line: the laptop turns drama queen and takes revenge — it dies
# at one percent and drags the unsaved document down with it.
LINE = (
    "Fine \u2014 I'll die at one percent, but I'm taking your "
    "unsaved document down with me."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
