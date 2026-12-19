"""Houseplant's one-line complaint: the text after a week without water."""

import os
import sys
from pathlib import Path

# Wounded dignity with a legal threat: the plant has had seven dry days
# to think, and it has spent them drafting paperwork. The cactus --
# the one housemate who thrives on neglect -- inherits everything,
# while the owner is left with the guilt and the evidence.
LINE = (
    "hi, quick update: a week without water, so i've updated my will "
    "— the cactus gets everything, you get the guilt and my crispy corpse."
)


def main() -> None:
    if len(sys.argv) > 1:
        target = Path(sys.argv[1])
    else:
        target = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
