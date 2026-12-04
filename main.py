#!/usr/bin/env python3
"""Write the excuse line to /output/entry.txt (deterministic, no input)."""

import os

EXCUSE = (
    "I read all three paragraphs, drafted a beautiful reply in my head, "
    "then my phone died at 1% and autocorrect rebuilt my entire emotional "
    "response from a single surviving letter: k."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
