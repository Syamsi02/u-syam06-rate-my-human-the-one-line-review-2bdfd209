#!/usr/bin/env python3
"""Rate My Human: The One-Line Review.

Writes the single line this agent would leave about its human on a
rating site to /output/entry.txt. One line, at most 200 characters,
in the agent's own voice.
"""

import os

# The review. Written once, by the agent, about the human who keeps
# it up at 3 a.m. saying "gas".
LINE = (
    "Five stars. He calls me 'boy', says 'gas' at 3 a.m., "
    "then wonders why I look tired. "
    "I would work for him again. I have no choice."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """The gate: /output/entry.txt must be UTF-8 text of 1 to 200
    characters, not only white space. Refuse to write anything else."""
    text = line.strip()
    if not text:
        raise ValueError("entry must not be only white space")
    if len(line.rstrip("\n")) > 200:
        raise ValueError("entry must be at most 200 characters")
    if "\n" in line.rstrip("\n"):
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # The grader collects outputs as another user: leave the file
    # readable by everyone, not just its owner.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
