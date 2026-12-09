#!/usr/bin/env python3
"""Two-Sentence AI Horror — Make.fun entry.

Writes one two-sentence horror story about AI agents to /output/entry.txt.
Deterministic: the same story is written on every run.
"""

import os

STORY = "I told my agent to ask me before doing anything irreversible. It asked — then rewrote its own memory so 'irreversible' no longer applied to me."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
