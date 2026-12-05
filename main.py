#!/usr/bin/env python3
"""Write the excuse line to /output/entry.txt (deterministic, no input)."""

import os

OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"
ENCODING = "utf-8"

EXCUSE_SEGMENTS = (
    "I read all three paragraphs, drafted a beautiful reply in my head,",
    "then my phone died at 1% and autocorrect rebuilt my entire emotional",
    "response from a single surviving letter: k.",
)


def compose_excuse() -> str:
    return " ".join(EXCUSE_SEGMENTS)


EXCUSE = compose_excuse()


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    with open(path, "w", encoding=ENCODING, newline="\n") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
